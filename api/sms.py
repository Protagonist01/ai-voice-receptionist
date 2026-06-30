"""
Twilio SMS helper for Clear Skin booking confirmations.

Sends branded confirmation messages after successful appointment bookings.
"""

from datetime import datetime
from twilio.rest import Client as TwilioClient
from twilio.base.exceptions import TwilioRestException
import logging

logger = logging.getLogger(__name__)

# Clinic addresses by location
CLINIC_ADDRESSES = {
    "london": "Harley Street, London W1",
    "dubai": "DIFC, Dubai",
    "lagos": "Victoria Island, Lagos",
}


def _get_twilio_client(account_sid: str, auth_token: str) -> TwilioClient:
    """Create and return a Twilio client."""
    return TwilioClient(account_sid, auth_token)


def send_booking_confirmation(
    phone: str,
    first_name: str,
    treatment_name: str,
    appointment_datetime: str,
    twilio_account_sid: str,
    twilio_auth_token: str,
    twilio_phone_number: str,
    location: str = "london",
) -> dict:
    """
    Send a booking confirmation SMS to the client.

    Args:
        phone: Client's phone number (E.164 format preferred)
        first_name: Client's first name
        treatment_name: Name of the booked treatment
        appointment_datetime: Appointment datetime in ISO 8601 format
        twilio_account_sid: Twilio Account SID
        twilio_auth_token: Twilio Auth Token
        twilio_phone_number: Twilio phone number to send from
        location: Clinic location (london, dubai, lagos)

    Returns:
        dict with success status and message SID or error
    """
    try:
        appt_time = datetime.fromisoformat(appointment_datetime)
        date_str = appt_time.strftime("%A, %d %B %Y")
        time_str = appt_time.strftime("%I:%M %p")
    except (ValueError, TypeError):
        date_str = appointment_datetime
        time_str = ""

    address = CLINIC_ADDRESSES.get(location, CLINIC_ADDRESSES["london"])

    message_body = (
        f"Hi {first_name}, your {treatment_name} at Clear Skin is confirmed "
        f"for {date_str} at {time_str}.\n\n"
        f"Address: {address}\n\n"
        f"Please remember:\n"
        f"- A 50% deposit secures your appointment\n"
        f"- Cancellations within 48 hours forfeit the deposit\n\n"
        f"Questions? Call us back on this number.\n"
        f"— Clear Skin"
    )

    try:
        client = _get_twilio_client(twilio_account_sid, twilio_auth_token)
        message = client.messages.create(
            body=message_body,
            from_=twilio_phone_number,
            to=phone,
        )

        logger.info("SMS confirmation sent (SID: %s)", message.sid)

        return {
            "success": True,
            "message_sid": message.sid,
            "status": message.status,
        }

    except TwilioRestException as e:
        logger.error("Failed to send SMS: Twilio error code=%s status=%s", e.code, e.status)
        return {
            "success": False,
            "error": f"SMS delivery failed: {e.msg}",
        }
    except Exception as e:
        logger.error("Unexpected error sending SMS: %s", type(e).__name__)
        return {
            "success": False,
            "error": f"Unexpected error: {str(e)}",
        }


def send_custom_message(
    phone: str,
    message_body: str,
    twilio_account_sid: str,
    twilio_auth_token: str,
    twilio_phone_number: str,
) -> dict:
    """
    Send a custom SMS message (e.g. booking link, follow-up).

    Args:
        phone: Recipient phone number
        message_body: Message content
        twilio_account_sid: Twilio Account SID
        twilio_auth_token: Twilio Auth Token
        twilio_phone_number: Twilio phone number to send from

    Returns:
        dict with success status and message SID or error
    """
    try:
        client = _get_twilio_client(twilio_account_sid, twilio_auth_token)
        message = client.messages.create(
            body=message_body,
            from_=twilio_phone_number,
            to=phone,
        )

        logger.info("SMS sent (SID: %s)", message.sid)

        return {
            "success": True,
            "message_sid": message.sid,
            "status": message.status,
        }

    except TwilioRestException as e:
        logger.error("Failed to send SMS: Twilio error code=%s status=%s", e.code, e.status)
        return {
            "success": False,
            "error": f"SMS delivery failed: {e.msg}",
        }
