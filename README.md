# Clear Skin — AI Voice Receptionist (Amara)

> An AI-powered voice receptionist for Clear Skin, a premium aesthetic clinic with locations in London, Dubai, and Lagos. Amara handles inbound calls, answers questions, checks live appointment availability, books treatments, and sends SMS confirmations — all in real time.

---

## Table of Contents

- [Overview](#overview)
- [Architecture](#architecture)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
  - [Prerequisites](#prerequisites)
  - [Installation](#installation)
  - [Environment Variables](#environment-variables)
  - [Running the API Server](#running-the-api-server)
- [VAPI Configuration](#vapi-configuration)
  - [Setting Up the Assistant](#setting-up-the-assistant)
  - [Webhook Integration](#webhook-integration)
- [API Reference](#api-reference)
  - [Health Check](#health-check)
  - [VAPI Webhook](#vapi-webhook)
  - [Tool: check_availability](#tool-check_availability)
  - [Tool: create_booking](#tool-create_booking)
- [SMS Confirmations](#sms-confirmations)
- [Demo Mode (Mock Acuity)](#demo-mode-mock-acuity)
- [Deployment](#deployment)
- [Limitations & Known Gaps](#limitations--known-gaps)

---

## Overview

Amara is a voice AI receptionist built for Clear Skin — a fictional premium medi-spa brand used as a demonstration vehicle. When a caller rings the clinic number, Amara answers, has a natural conversation, and can:

1. Answer questions about treatments, products, pricing, clinic policies, and aftercare
2. Check real-time appointment availability for any of the 8 treatment types
3. Complete bookings end-to-end, capturing the caller's name and auto-detecting their phone number from caller ID
4. Send an SMS confirmation immediately after a successful booking via Twilio

The system is production-patterned: it uses real integrations (VAPI, ElevenLabs, Deepgram, Twilio) with a mock Acuity Scheduling layer for demo use.

---

## Architecture

```
Caller (Phone)
     │
     ▼
 VAPI Platform
  ├── Transcription   → Deepgram Nova-2
  ├── LLM             → GPT-4o (fallback: Claude 3.5 Sonnet)
  └── Voice Synthesis → ElevenLabs Turbo v2.5
     │
     │  Tool Calls (HTTP POST)
     ▼
 FastAPI Webhook Server  (api/main.py)
  ├── /health              → liveness probe
  └── /api/vapi-tools      → routes tool calls
       ├── check_availability  → api/acuity.py (mock)
       └── create_booking      → api/acuity.py (mock)
                                    └── api/sms.py → Twilio SMS
```

Every time Amara needs to check availability or confirm a booking, VAPI sends a real-time HTTP POST to the FastAPI webhook. The server executes the tool, returns a structured result, and VAPI reads it aloud to the caller.

---

## Features

| Feature | Status |
|---|---|
| Natural voice conversation (ElevenLabs) | ✅ Live |
| Speech-to-text transcription (Deepgram) | ✅ Live |
| GPT-4o powered responses | ✅ Live |
| Availability lookup (`check_availability`) | ✅ Live (mocked) |
| Appointment booking (`create_booking`) | ✅ Live (mocked) |
| Caller ID auto-capture (no phone number asked) | ✅ Live |
| SMS booking confirmation (Twilio) | ✅ Live |
| End-of-call analytics & structured data extraction | ✅ Live |
| VAPI legacy + new payload format support | ✅ Live |
| Webhook secret validation (`Authorization: Bearer`) | ✅ Live |
| Acuity Scheduling (real CRM) | 🔄 Mock only |
| Cancellation / rescheduling | ⚠️ Conversational only (no API action) |
| Inbound SMS handling | ❌ Not implemented |
| Payment processing | ❌ Not implemented |

---

## Tech Stack

| Layer | Technology |
|---|---|
| Voice AI Platform | [VAPI](https://vapi.ai) |
| LLM | OpenAI GPT-4o (fallback: Claude 3.5 Sonnet) |
| Voice Synthesis | [ElevenLabs](https://elevenlabs.io) Turbo v2.5 |
| Speech-to-Text | [Deepgram](https://deepgram.com) Nova-2 |
| Backend API | [FastAPI](https://fastapi.tiangolo.com) + Uvicorn |
| SMS | [Twilio](https://twilio.com) |
| Booking System | Acuity Scheduling (mocked for demo) |
| Frontend Component | Next.js / React (TSX) |
| Runtime | Python 3.11+ |

---

## Project Structure

```
ai-receptionist/
│
├── api/                        # FastAPI webhook server
│   ├── main.py                 # App entrypoint, routes, tool dispatch
│   ├── acuity.py               # Acuity Scheduling integration (currently mocked)
│   ├── sms.py                  # Twilio SMS confirmation helper
│   └── __init__.py
│
├── vapi/                       # VAPI assistant configuration
│   ├── assistant_config.json   # Full VAPI assistant schema (tools, voice, model)
│   └── system_prompt.txt       # Amara's complete system prompt
│
├── website/                    # Frontend component
│   └── voice-receptionist/
│       ├── VoiceReceptionist.tsx        # React component (embedded demo widget)
│       └── VoiceReceptionist.module.css # Component styles
│
├── context/                    # Reference & brand documentation
│   ├── AI_Voice_Receptionist_PRD.md    # Product requirements document
│   └── CLEAR_SKIN_BRAND.md             # Brand identity & tone guidelines
│
├── .env.example                # Environment variable template
├── requirements.txt            # Python dependencies
├── test_api.py                 # Basic API smoke tests
└── README.md
```

---

## Getting Started

### Prerequisites

- Python 3.11 or higher
- A [VAPI](https://vapi.ai) account and an assistant configured (see [VAPI Configuration](#vapi-configuration))
- A [Twilio](https://twilio.com) account with an SMS-capable phone number
- A publicly accessible URL for the webhook (e.g. via [ngrok](https://ngrok.com) for local dev, or a deployed server)

### Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd ai-receptionist

# Create and activate a virtual environment
python -m venv .venv
.venv\Scripts\activate      # Windows
# source .venv/bin/activate   # macOS / Linux

# Install dependencies
pip install -r requirements.txt
```

### Environment Variables

Copy `.env.example` to `.env` and fill in your credentials:

```bash
copy .env.example .env
```

| Variable | Description |
|---|---|
| `TWILIO_ACCOUNT_SID` | Your Twilio Account SID (starts with `AC`) |
| `TWILIO_AUTH_TOKEN` | Your Twilio Auth Token |
| `TWILIO_PHONE_NUMBER` | Twilio phone number in E.164 format (e.g. `+44...`) |
| `VAPI_API_KEY` | Your VAPI API key |
| `ACUITY_USER_ID` | Acuity Scheduling User ID (unused in mock mode) |
| `ACUITY_API_KEY` | Acuity Scheduling API Key (unused in mock mode) |
| `VAPI_WEBHOOK_SECRET` | Required secret for webhook request validation |
| `VAPI_ALLOW_INSECURE_WEBHOOKS` | Optional local-only bypass. Set to `true` only for isolated testing without VAPI auth |

> **Never commit your `.env` file.** It is listed in `.gitignore`.

### Running the API Server

```bash
# From the project root
python api/main.py
```

The server starts on `http://0.0.0.0:8000` with hot-reload enabled.

For local development with VAPI, expose your local server using ngrok:

```bash
ngrok http 8000
```

Copy the generated HTTPS URL and use it as your webhook base URL in VAPI (e.g. `https://xxxx.ngrok.io/api/vapi-tools`).

To verify the server is running:

```
GET http://localhost:8000/health
```

To run the local behavior checks:

```bash
python test_api.py
```

---

## VAPI Configuration

### Setting Up the Assistant

The `vapi/assistant_config.json` file contains the full VAPI assistant definition. Before importing it:

1. Replace `{{SYSTEM_PROMPT}}` with the contents of `vapi/system_prompt.txt`
2. Replace `{{YOUR_WEBHOOK_URL}}` with your public webhook base URL
3. Replace `{{YOUR_WEBHOOK_SECRET}}` with your chosen webhook secret. The same value must be set as `VAPI_WEBHOOK_SECRET` in the API environment

Then import the config into your VAPI dashboard or use the VAPI API to create the assistant programmatically.

**Key assistant settings:**

| Setting | Value |
|---|---|
| LLM | GPT-4o (fallback: Claude 3.5 Sonnet) |
| Temperature | 0.7 |
| Voice | ElevenLabs — Rachel (`21m00Tcm4TlvDq8ikWAM`) |
| Voice Model | `eleven_turbo_v2_5` |
| Transcriber | Deepgram Nova-2 |
| Max call duration | 10 minutes |
| Silence timeout | 30 seconds |

### Webhook Integration

VAPI calls your server at `POST /api/vapi-tools` for every tool invocation. The server handles all current VAPI payload formats:

| Message Type | Handling |
|---|---|
| `tool-calls` | Dispatches to `check_availability` or `create_booking` |
| `function-call` | Legacy format — handled identically |
| `end-of-call-report` | Logs call summary and duration |
| `status-update` | Acknowledged and logged |
| `hang` | Acknowledged and logged |

---

## API Reference

### Health Check

```
GET /health
```

**Response:**
```json
{
  "status": "healthy",
  "service": "Clear Skin VAPI Webhook",
  "timestamp": "2026-04-07T16:00:00.000000"
}
```

### VAPI Webhook

```
POST /api/vapi-tools
```

Receives all VAPI event messages. Routes `tool-calls` messages to the appropriate tool handler.

### Tool: check_availability

Called when the caller asks about appointment availability.

**Parameters:**

| Parameter | Type | Required | Description |
|---|---|---|---|
| `appointment_type_id` | string | ✅ | Treatment slug (see list below) |
| `date` | string | ✅ | Date in `YYYY-MM-DD` format |
| `location` | string | ❌ | `london`, `dubai`, or `lagos` (default: `london`) |

**Treatment ID mapping:**

| Treatment | appointment_type_id |
|---|---|
| Skin Analysis | `skin_analysis` |
| Clinical Facial | `clinical_facial` |
| Volume Treatment | `volume_treatment` |
| Expression Reset | `expression_reset` |
| Laser Renewal | `laser_renewal` |
| HydraRevive | `hydrarevive` |
| BioRevive | `biorevive` |
| Light Therapy | `light_therapy` |

**Response (success):**
```json
{
  "available_slots": [
    { "time": "09:15 AM", "datetime": "2026-04-08T09:15:00" },
    { "time": "02:30 PM", "datetime": "2026-04-08T14:30:00" }
  ],
  "message": "We have 2 available slots for Clinical Facial on Tuesday, 08 April."
}
```

### Tool: create_booking

Called when the caller confirms they want to book.

**Parameters:**

| Parameter | Type | Required | Description |
|---|---|---|---|
| `appointment_type_id` | string | ✅ | Treatment slug |
| `datetime` | string | ✅ | ISO 8601 datetime (e.g. `2026-04-08T14:30:00`) |
| `first_name` | string | ✅ | Caller's first name |
| `last_name` | string | ✅ | Caller's last name |
| `phone` | string | ✅ | Caller's phone number (auto-filled from caller ID) |
| `email` | string | ❌ | Caller's email address |
| `location` | string | ❌ | Clinic location (default: `london`) |

**Response (success):**
```json
{
  "success": true,
  "appointment_id": "mock_1744041600",
  "message": "Your Clinical Facial has been booked for Tuesday, 08 April at 02:30 PM. A 50% deposit is required to secure the appointment. A confirmation message has been sent to your phone.",
  "treatment_name": "Clinical Facial",
  "datetime": "2026-04-08T14:30:00",
  "client_name": "Jane Smith",
  "client_phone": "+447700900000",
  "sms_sent": true
}
```

---

## SMS Confirmations

After a successful booking, the server automatically sends a branded SMS to the caller via Twilio. The message includes:

- The client's first name
- Treatment name and appointment date/time
- Clinic address for the selected location
- 50% deposit reminder
- Cancellation policy reminder

The SMS sends from the configured `TWILIO_PHONE_NUMBER`. If Twilio is unavailable (e.g. missing credentials), the booking still succeeds and the failure is logged — the SMS error does not surface to the caller.

---

## Demo Mode (Mock Acuity)

The `api/acuity.py` module is a **mock** of the Acuity Scheduling API. Real Acuity integration requires a paid Acuity plan with API access. The mock:

- Always returns realistic time slots for weekdays (3 slots) and Saturdays (2 slots)
- Returns "closed" for Sundays
- Simulates API latency (0.8s for availability, 1.2s for bookings) to make the voice agent feel natural
- Generates fake appointment IDs (`mock_<timestamp>`)
- Does **not** persist bookings to any database

To connect to a real Acuity account, replace the functions in `acuity.py` with authenticated HTTP calls to the [Acuity Scheduling API](https://developers.acuityscheduling.com/).

---

## Deployment

The API server is a standard ASGI application and can be deployed on any platform that supports Python.

**Recommended platforms:** Railway, Render, Fly.io, or any VPS.

**Production startup command:**

```bash
uvicorn api.main:app --host 0.0.0.0 --port 8000
```

**Required environment variables** must be set in your hosting platform's dashboard (see [Environment Variables](#environment-variables)).

**Health check endpoint:** `GET /health` — configure this in your platform for uptime monitoring.

> After deployment, update the `serverUrl` in your VAPI assistant configuration to point to your live server URL.

---

## Limitations & Known Gaps

| Area | Detail |
|---|---|
| **Booking persistence** | Bookings are mocked and not stored. Swap `acuity.py` for real Acuity API calls when ready for production. |
| **Cancellations & reschedules** | Amara handles these conversationally but takes no live API action — a human must process them manually. |
| **Inbound SMS** | The system only sends outbound SMS confirmations. There is no inbound SMS handling or two-way messaging. |
| **Payments** | The 50% deposit is communicated verbally but no payment is collected during the call. |
| **Multi-location availability** | The mock respects each location's open/closed days, but it still returns fixed demo slots rather than querying a live calendar. |
| **HIPAA** | `hipaaEnabled` is set to `false` in the VAPI config. Do not use this system to handle protected health information without a full HIPAA compliance review. |
