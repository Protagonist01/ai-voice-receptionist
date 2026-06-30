"""
Clear Skin — VAPI Webhook Server

FastAPI application that handles tool calls from the VAPI voice agent.
VAPI sends POST requests to /api/vapi-tools when the agent invokes
check_availability or create_booking tools during a call.
"""

import logging
import os
from contextlib import asynccontextmanager
from datetime import datetime

from dotenv import load_dotenv
from fastapi import Depends, FastAPI, HTTPException, Request, Security
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Any, Optional

try:
    from .acuity import check_availability, create_booking
    from .sms import send_booking_confirmation
except ImportError:  # Allows `python api/main.py` and `cd api && uvicorn main:app`.
    from acuity import check_availability, create_booking
    from sms import send_booking_confirmation

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger("clear_skin_api")


# ---------------------------------------------------------------------------
# Environment config
# ---------------------------------------------------------------------------

TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID", "")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN", "")
TWILIO_PHONE_NUMBER = os.getenv("TWILIO_PHONE_NUMBER", "")
ACUITY_USER_ID = os.getenv("ACUITY_USER_ID", "")
ACUITY_API_KEY = os.getenv("ACUITY_API_KEY", "")
VAPI_WEBHOOK_SECRET = os.getenv("VAPI_WEBHOOK_SECRET", "")
VAPI_ALLOW_INSECURE_WEBHOOKS = os.getenv("VAPI_ALLOW_INSECURE_WEBHOOKS", "").lower() == "true"


# ---------------------------------------------------------------------------
# Webhook security
# ---------------------------------------------------------------------------

_bearer_scheme = HTTPBearer(auto_error=False)


async def verify_webhook_secret(
    credentials: Optional[HTTPAuthorizationCredentials] = Security(_bearer_scheme),
) -> None:
    """
    Validate the VAPI webhook secret.

    VAPI sends the webhook secret as a Bearer token in the Authorization
    header on every request. The webhook endpoint rejects requests unless
    VAPI_WEBHOOK_SECRET is configured, except when the developer explicitly
    opts into insecure local testing with VAPI_ALLOW_INSECURE_WEBHOOKS=true.
    """
    if not VAPI_WEBHOOK_SECRET:
        if VAPI_ALLOW_INSECURE_WEBHOOKS:
            logger.warning("Webhook request allowed without a secret because insecure local mode is enabled")
            return
        logger.error("Webhook request rejected: VAPI_WEBHOOK_SECRET is not configured")
        raise HTTPException(status_code=503, detail="Webhook secret is not configured")

    token = credentials.credentials if credentials else None
    if token != VAPI_WEBHOOK_SECRET:
        logger.warning("Webhook request rejected: invalid or missing Bearer token")
        raise HTTPException(status_code=401, detail="Unauthorised: invalid webhook secret")


# ---------------------------------------------------------------------------
# App lifecycle
# ---------------------------------------------------------------------------

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application startup and shutdown."""
    logger.info("Clear Skin VAPI webhook server starting")

    # Validate required env vars
    missing = []
    for var_name in ["TWILIO_ACCOUNT_SID", "TWILIO_AUTH_TOKEN", "TWILIO_PHONE_NUMBER",
                     "ACUITY_USER_ID", "ACUITY_API_KEY", "VAPI_WEBHOOK_SECRET"]:
        if not os.getenv(var_name):
            missing.append(var_name)

    if missing:
        logger.warning(
            "Missing environment variables: %s — some features will not work",
            ", ".join(missing),
        )
        if "VAPI_WEBHOOK_SECRET" in missing and not VAPI_ALLOW_INSECURE_WEBHOOKS:
            logger.warning("Webhook tool calls will be rejected until VAPI_WEBHOOK_SECRET is configured")
    else:
        logger.info("All environment variables configured")

    yield
    logger.info("Clear Skin VAPI webhook server shutting down")


# ---------------------------------------------------------------------------
# FastAPI app
# ---------------------------------------------------------------------------

app = FastAPI(
    title="Clear Skin — VAPI Webhook API",
    description="Webhook endpoint for the Clear Skin AI Voice Receptionist (Amara). "
                "Handles tool calls from VAPI for appointment availability and booking.",
    version="1.0.0",
    lifespan=lifespan,
)

# CORS — allow VAPI and local development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---------------------------------------------------------------------------
# Models
# ---------------------------------------------------------------------------

class ToolCallMessage(BaseModel):
    """Represents a VAPI tool call payload."""
    message: dict[str, Any]


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------

@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "service": "Clear Skin VAPI Webhook",
        "timestamp": datetime.utcnow().isoformat(),
    }


@app.post("/api/vapi-tools", dependencies=[Depends(verify_webhook_secret)])
async def handle_vapi_webhook(request: Request):
    """
    Main webhook endpoint for VAPI tool calls.

    VAPI sends a POST request here whenever the voice agent invokes a tool.
    The payload contains the tool name and parameters, and we return the
    result for the agent to speak back to the caller.

    Supported tools:
    - check_availability: Check appointment slots for a date/treatment
    - create_booking: Book an appointment and send SMS confirmation
    """
    try:
        payload = await request.json()
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid JSON payload")

    logger.info("Received VAPI webhook: %s", _safe_log(payload))

    # VAPI sends the tool call inside the 'message' object
    message = payload.get("message", {})
    message_type = message.get("type", "")

    # Handle different VAPI message types
    if message_type == "tool-calls":
        return await _handle_tool_calls(message)
    elif message_type == "function-call":
        # Legacy VAPI format
        return await _handle_function_call(message)
    elif message_type == "end-of-call-report":
        return _handle_call_report(message)
    elif message_type == "status-update":
        logger.info("Call status update: %s", message.get("status", "unknown"))
        return {"status": "acknowledged"}
    elif message_type == "hang":
        logger.info("Call ended")
        return {"status": "acknowledged"}
    else:
        # Try to extract tool call from top-level payload (VAPI format varies)
        tool_name = payload.get("name") or message.get("functionCall", {}).get("name")
        if tool_name:
            parameters = payload.get("parameters", {}) or message.get("functionCall", {}).get("parameters", {})
            return await _execute_tool(tool_name, parameters)

        logger.warning("Unknown message type: %s", message_type)
        return {"status": "acknowledged"}


async def _handle_tool_calls(message: dict) -> dict:
    """Handle VAPI tool-calls message type (supports both legacy and new VAPI payload formats)."""
    # VAPI recently moved from toolCalls (nested) to toolCallList (flat)
    tool_calls = message.get("toolCallList", []) or message.get("toolCalls", [])
    results = []

    # Extract the caller's phone number from the VAPI payload automatically.
    # VAPI passes this as message.call.customer.number — so Amara never needs
    # to ask for it explicitly and we use it as a fallback in create_booking.
    caller_number = (
        message.get("call", {})
        .get("customer", {})
        .get("number", "")
    )
    if caller_number:
        logger.info("Caller number auto-captured")

    for tool_call in tool_calls:
        tool_id = tool_call.get("id", "")
        
        # New format (toolCallList): name/arguments are top-level in the tool_call object
        # Old format (toolCalls): name/arguments are nested inside a 'function' object
        function_obj = tool_call.get("function", {})
        tool_name = tool_call.get("name") or function_obj.get("name", "")
        parameters = tool_call.get("arguments") or function_obj.get("arguments", {})

        # If arguments is a string, parse it
        if isinstance(parameters, str):
            import json
            try:
                parameters = json.loads(parameters)
            except json.JSONDecodeError:
                parameters = {}

        result = await _execute_tool(tool_name, parameters, caller_number=caller_number)
        results.append({
            "toolCallId": tool_id,
            "result": result,
        })

    return {"results": results}


async def _handle_function_call(message: dict) -> dict:
    """Handle legacy VAPI function-call message type."""
    function_call = message.get("functionCall", {})
    tool_name = function_call.get("name", "")
    parameters = function_call.get("parameters", {})
    caller_number = (
        message.get("call", {})
        .get("customer", {})
        .get("number", "")
    )
    return await _execute_tool(tool_name, parameters, caller_number=caller_number)


def _handle_call_report(message: dict) -> dict:
    """Log end-of-call report for analytics."""
    duration = message.get("durationSeconds", 0)
    logger.info("Call ended | Duration: %ds", duration)
    return {"status": "acknowledged"}


async def _execute_tool(tool_name: str, parameters: dict, caller_number: str = "") -> dict:
    """Route a tool call to the appropriate handler."""
    logger.info("Executing tool: %s with parameters: %s", tool_name, _safe_params(parameters))

    if tool_name == "check_availability":
        return await _tool_check_availability(parameters)

    elif tool_name == "create_booking":
        return await _tool_create_booking(parameters, caller_number=caller_number)

    else:
        logger.warning("Unknown tool requested: %s", tool_name)
        return {
            "error": f"Unknown tool: {tool_name}",
            "message": "I apologise, I was not able to process that request. Let me take your details and have a team member assist you directly.",
        }


async def _tool_check_availability(params: dict) -> dict:
    """Handle check_availability tool call."""
    appointment_type_id = params.get("appointment_type_id", "")
    date = params.get("date", "")
    location = params.get("location", "london")

    if not appointment_type_id or not date:
        return {
            "error": "Missing required parameters: appointment_type_id and date",
            "message": "I need to know which treatment you are interested in and your preferred date to check availability.",
        }

    result = await check_availability(
        appointment_type_id=appointment_type_id,
        date=date,
        acuity_user_id=ACUITY_USER_ID,
        acuity_api_key=ACUITY_API_KEY,
        location=location,
    )

    return result


async def _tool_create_booking(params: dict, caller_number: str = "") -> dict:
    """Handle create_booking tool call, then send SMS confirmation."""
    # Auto-fill the phone number from the caller ID if the LLM didn't collect it.
    if not params.get("phone") and caller_number:
        params["phone"] = caller_number
        logger.info("Phone number auto-filled from caller ID")

    required = ["appointment_type_id", "datetime", "first_name", "last_name", "phone"]
    missing = [f for f in required if not params.get(f)]

    if missing:
        if missing == ["phone"]:
            message = (
                "I could not automatically capture your phone number. "
                "Could you confirm the best contact number for the booking?"
            )
        else:
            message = "I need a few more details to complete the booking. Could you confirm your full name and contact number?"

        return {
            "error": f"Missing required parameters: {', '.join(missing)}",
            "message": message,
        }

    result = await create_booking(
        appointment_type_id=params["appointment_type_id"],
        dt=params["datetime"],
        first_name=params["first_name"],
        last_name=params["last_name"],
        phone=params["phone"],
        acuity_user_id=ACUITY_USER_ID,
        acuity_api_key=ACUITY_API_KEY,
        email=params.get("email"),
        location=params.get("location", "london"),
    )

    # If booking was successful, send SMS confirmation
    if result.get("success"):
        treatment_name = result.get("treatment_name", "appointment")
        appointment_dt = result.get("datetime", params["datetime"])

        sms_result = send_booking_confirmation(
            phone=params["phone"],
            first_name=params["first_name"],
            treatment_name=treatment_name,
            appointment_datetime=appointment_dt,
            twilio_account_sid=TWILIO_ACCOUNT_SID,
            twilio_auth_token=TWILIO_AUTH_TOKEN,
            twilio_phone_number=TWILIO_PHONE_NUMBER,
            location=params.get("location", "london"),
        )

        if sms_result.get("success"):
            result["sms_sent"] = True
            result["message"] += " A confirmation message has been sent to your phone."
            logger.info("Booking + SMS confirmation successful")
        else:
            result["sms_sent"] = False
            logger.warning("Booking succeeded but SMS failed")

    return result


def _safe_log(payload: dict) -> str:
    """Create a safe-to-log summary of the payload (no sensitive data)."""
    message = payload.get("message", {})
    return (
        f"type={message.get('type', 'unknown')}, "
        f"call_id={message.get('call', {}).get('id', 'n/a')}"
    )


def _safe_params(params: dict) -> dict:
    """Return a redacted copy of tool parameters for logs."""
    sensitive_fields = {"first_name", "last_name", "phone", "email"}
    return {
        key: "[redacted]" if key in sensitive_fields and value else value
        for key, value in params.items()
    }


# ---------------------------------------------------------------------------
# Run
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info",
    )
