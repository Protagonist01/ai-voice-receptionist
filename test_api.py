"""Behavior checks for the Clear Skin VAPI webhook API."""

import os

from fastapi.testclient import TestClient


os.environ["VAPI_WEBHOOK_SECRET"] = "test-secret"

from api import main  # noqa: E402


AUTH_HEADERS = {"Authorization": "Bearer test-secret"}


def make_client() -> TestClient:
    """Create a test client with SMS delivery stubbed out."""
    main.send_booking_confirmation = lambda **_: {
        "success": True,
        "message_sid": "SM_test",
        "status": "queued",
    }
    return TestClient(main.app)


def post_tool(client: TestClient, tool_name: str, arguments: dict, caller_number: str = ""):
    payload = {
        "message": {
            "type": "tool-calls",
            "call": {"customer": {"number": caller_number}},
            "toolCallList": [
                {
                    "id": f"{tool_name}_1",
                    "name": tool_name,
                    "arguments": arguments,
                }
            ],
        }
    }
    return client.post("/api/vapi-tools", headers=AUTH_HEADERS, json=payload)


def first_result(response):
    assert response.status_code == 200, response.text
    return response.json()["results"][0]["result"]


def test_health_check():
    client = make_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_webhook_rejects_missing_auth():
    client = make_client()
    response = client.post("/api/vapi-tools", json={"message": {"type": "status-update"}})
    assert response.status_code == 401


def test_check_availability_respects_location_hours():
    client = make_client()

    dubai_sunday = first_result(
        post_tool(
            client,
            "check_availability",
            {"appointment_type_id": "skin_analysis", "date": "2026-06-07", "location": "dubai"},
        )
    )
    assert len(dubai_sunday["available_slots"]) == 3

    dubai_saturday = first_result(
        post_tool(
            client,
            "check_availability",
            {"appointment_type_id": "skin_analysis", "date": "2026-06-06", "location": "dubai"},
        )
    )
    assert dubai_saturday["available_slots"] == []
    assert "closed on Saturdays" in dubai_saturday["message"]


def test_booking_rejects_closed_days_and_unavailable_times():
    client = make_client()

    closed_day = first_result(
        post_tool(
            client,
            "create_booking",
            {
                "appointment_type_id": "skin_analysis",
                "datetime": "2026-06-07T09:15:00",
                "first_name": "Jane",
                "last_name": "Smith",
                "phone": "+447700900000",
                "location": "london",
            },
        )
    )
    assert closed_day["success"] is False
    assert "closed on Sundays" in closed_day["message"]

    unavailable_time = first_result(
        post_tool(
            client,
            "create_booking",
            {
                "appointment_type_id": "skin_analysis",
                "datetime": "2026-06-08T11:00:00",
                "first_name": "Jane",
                "last_name": "Smith",
                "phone": "+447700900000",
                "location": "london",
            },
        )
    )
    assert unavailable_time["success"] is False
    assert unavailable_time["available_slots"]


def test_booking_uses_caller_id_when_phone_argument_is_missing():
    client = make_client()

    result = first_result(
        post_tool(
            client,
            "create_booking",
            {
                "appointment_type_id": "skin_analysis",
                "datetime": "2026-06-08T09:15:00",
                "first_name": "Jane",
                "last_name": "Smith",
                "location": "london",
            },
            caller_number="+447700900000",
        )
    )

    assert result["success"] is True
    assert result["client_phone"] == "+447700900000"
    assert result["sms_sent"] is True


def test_booking_asks_for_phone_when_caller_id_is_missing():
    client = make_client()

    result = first_result(
        post_tool(
            client,
            "create_booking",
            {
                "appointment_type_id": "skin_analysis",
                "datetime": "2026-06-08T09:15:00",
                "first_name": "Jane",
                "last_name": "Smith",
                "location": "london",
            },
        )
    )

    assert "phone" in result["error"]
    assert "automatically capture" in result["message"]


if __name__ == "__main__":
    tests = [
        test_health_check,
        test_webhook_rejects_missing_auth,
        test_check_availability_respects_location_hours,
        test_booking_rejects_closed_days_and_unavailable_times,
        test_booking_uses_caller_id_when_phone_argument_is_missing,
        test_booking_asks_for_phone_when_caller_id_is_missing,
    ]

    for test in tests:
        test()
        print(f"PASS: {test.__name__}")
