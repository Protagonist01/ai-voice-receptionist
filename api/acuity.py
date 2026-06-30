"""
Mock Booking API integration for Clear Skin Demo.

Since Acuity Scheduling API requires a paid tier, this module mocks
the scheduling engine for demo purposes. It will return realistic fake 
time slots and simply return "success" on booking, allowing the demo 
to proceed to the Twilio SMS confirmation step without needing a paid CRM.
"""

import asyncio
from datetime import datetime
from typing import Optional
from uuid import uuid4

# Human-readable treatment names for SMS confirmations
TREATMENT_NAMES = {
    "skin_analysis": "Skin Analysis",
    "clinical_facial": "Clinical Facial",
    "volume_treatment": "Volume Treatment",
    "expression_reset": "Expression Reset",
    "laser_renewal": "Laser Renewal",
    "hydrarevive": "HydraRevive",
    "biorevive": "BioRevive",
    "light_therapy": "Light Therapy",
}

WEEKDAY_SLOTS = [
    ("09:15 AM", "09:15:00"),
    ("02:30 PM", "14:30:00"),
    ("04:45 PM", "16:45:00"),
]

SHORT_DAY_SLOTS = [
    ("10:30 AM", "10:30:00"),
    ("01:15 PM", "13:15:00"),
]

LOCATION_NAMES = {
    "london": "London",
    "dubai": "Dubai",
    "lagos": "Lagos",
}


def _normalise_location(location: Optional[str]) -> str:
    """Return a supported location slug, defaulting to London."""
    value = (location or "london").strip().lower()
    return value if value in LOCATION_NAMES else "london"


def _treatment_name(appointment_type_id: str) -> str:
    return TREATMENT_NAMES.get(appointment_type_id, appointment_type_id.replace("_", " ").title())


def _format_slots(date: str, slots: list[tuple[str, str]]) -> list[dict]:
    return [{"time": label, "datetime": f"{date}T{time_value}"} for label, time_value in slots]


def _slots_for_date(parsed_date: datetime, date: str, location: Optional[str]) -> tuple[list[dict], str | None]:
    """
    Return mock slots plus a closed-day reason.

    London/Lagos: Monday-Friday full day, Saturday short day, Sunday closed.
    Dubai: Sunday-Thursday full day, Friday short day, Saturday closed.
    """
    location_slug = _normalise_location(location)
    weekday = parsed_date.weekday()  # Monday=0, Sunday=6

    if location_slug == "dubai":
        if weekday == 5:
            return [], "Saturday"
        if weekday == 4:
            return _format_slots(date, SHORT_DAY_SLOTS), None
        return _format_slots(date, WEEKDAY_SLOTS), None

    if weekday == 6:
        return [], "Sunday"
    if weekday == 5:
        return _format_slots(date, SHORT_DAY_SLOTS), None
    return _format_slots(date, WEEKDAY_SLOTS), None

async def check_availability(
    appointment_type_id: str,
    date: str,
    acuity_user_id: str,
    acuity_api_key: str,
    location: Optional[str] = None,
) -> dict:
    """Mock checking available appointment slots."""
    
    # Simulate slight API latency
    await asyncio.sleep(0.8)

    try:
        # Validate date format
        parsed_date = datetime.strptime(date, "%Y-%m-%d")
    except (ValueError, TypeError):
        return {
            "error": f"Invalid date format: '{date}'. Expected YYYY-MM-DD.",
            "available_slots": [],
        }

    treatment_name = _treatment_name(appointment_type_id)
    location_slug = _normalise_location(location)
    formatted_slots, closed_day = _slots_for_date(parsed_date, date, location_slug)

    if closed_day:
        location_name = LOCATION_NAMES[location_slug]
        return {
            "available_slots": [],
            "message": (
                f"Unfortunately, our {location_name} clinic is closed on {closed_day}s. "
                f"Shall I check another day for your {treatment_name}?"
            ),
        }

    return {
        "available_slots": formatted_slots,
        "message": (
            f"We have {len(formatted_slots)} available slots for {treatment_name} "
            f"at our {LOCATION_NAMES[location_slug]} clinic on {parsed_date.strftime('%A, %d %B')}."
        ),
    }


async def create_booking(
    appointment_type_id: str,
    dt: str,
    first_name: str,
    last_name: str,
    phone: str,
    acuity_user_id: str,
    acuity_api_key: str,
    email: Optional[str] = None,
    location: Optional[str] = None,
) -> dict:
    """Mock creating a booking."""
    
    # Simulate API latency (makes the voice agent 'think' for a moment)
    await asyncio.sleep(1.2)

    treatment_name = _treatment_name(appointment_type_id)
    location_slug = _normalise_location(location)
    
    try:
        appt_time = datetime.fromisoformat(dt)
    except (ValueError, TypeError):
        # Fallback if VAPI passes a weird string
        return {
            "error": "Failed to parse the appointment time.",
            "success": False
        }

    appointment_date = appt_time.strftime("%Y-%m-%d")
    requested_slot = appt_time.strftime("%Y-%m-%dT%H:%M:%S")
    available_slots, closed_day = _slots_for_date(appt_time, appointment_date, location_slug)

    if closed_day:
        return {
            "success": False,
            "error": f"The {LOCATION_NAMES[location_slug]} clinic is closed on {closed_day}s.",
            "message": (
                f"I am sorry, our {LOCATION_NAMES[location_slug]} clinic is closed on {closed_day}s. "
                f"Could I check another day for your {treatment_name}?"
            ),
            "available_slots": [],
        }

    if requested_slot not in {slot["datetime"] for slot in available_slots}:
        return {
            "success": False,
            "error": "Requested appointment time is not available.",
            "message": (
                f"That time is not currently available for {treatment_name}. "
                "Please choose one of the available slots."
            ),
            "available_slots": available_slots,
        }

    # Generate a fake appointment ID
    fake_id = f"mock_{uuid4().hex[:10]}"

    return {
        "success": True,
        "appointment_id": fake_id,
        "message": (
            f"Your {treatment_name} has been booked for "
            f"{appt_time.strftime('%A, %d %B at %I:%M %p')}. "
            f"A 50% deposit of the treatment cost is required to secure the appointment. "
            f"We will send you a confirmation message shortly."
        ),
        "treatment_name": treatment_name,
        "datetime": dt,
        "client_name": f"{first_name} {last_name}",
        "client_phone": phone,
    }
