<div align="center">

# 📞 Amara — AI Voice Receptionist

**Real-time voice AI for Clear Skin, a premium aesthetic clinic**

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Vapi](https://img.shields.io/badge/Vapi-Voice_AI-FF6B35?style=for-the-badge)](https://vapi.ai)
[![ElevenLabs](https://img.shields.io/badge/ElevenLabs-TTS-000000?style=for-the-badge)](https://elevenlabs.io)
[![Deepgram](https://img.shields.io/badge/Deepgram-STT-13EF93?style=for-the-badge)](https://deepgram.com)
[![Twilio](https://img.shields.io/badge/Twilio-SMS-F22F46?style=for-the-badge&logo=twilio&logoColor=white)](https://twilio.com)

&nbsp;

*Amara answers inbound calls, has natural conversations about treatments and pricing,*
*checks live appointment availability, books treatments end-to-end,*
*and sends branded SMS confirmations — all without human intervention.*

&nbsp;

[Getting Started](#-getting-started) · [Architecture](#-architecture) · [API Reference](#-api-reference) · [Deployment](#-deployment)

</div>

---

## How It Works

```
  📱 Caller dials the clinic
   ↓
  🎙️ Vapi answers — transcribes speech (Deepgram) → reasons (GPT-4o) → speaks (ElevenLabs)
   ↓
  🔧 When the caller asks about availability or wants to book:
      Vapi fires an HTTP POST → FastAPI webhook server → returns structured data
   ↓
  📨 After a successful booking, Twilio sends an SMS confirmation to the caller
```

---

## ✨ Features

| &nbsp; | Feature | Status |
| :---: | :--- | :--- |
| 🎙️ | Natural voice conversation via ElevenLabs | ✅ Live |
| 📝 | Real-time speech-to-text via Deepgram Nova-2 | ✅ Live |
| 🧠 | GPT-4o reasoning with Claude 3.5 Sonnet fallback | ✅ Live |
| 📅 | Availability lookup across 8 treatment types | ✅ Live (mocked) |
| ✍️ | End-to-end appointment booking | ✅ Live (mocked) |
| 📱 | Automatic Caller ID capture | ✅ Live |
| 💬 | Branded SMS booking confirmation via Twilio | ✅ Live |
| 📊 | Structured end-of-call analytics & data extraction | ✅ Live |
| 🔐 | Webhook signature validation (`Authorization: Bearer`) | ✅ Live |
| 🏥 | Acuity Scheduling CRM integration | 🟡 Mock only |
| 🔄 | Cancellations & rescheduling | 🟡 Conversational only |
| 📩 | Inbound SMS handling | ⬜ Planned |
| 💳 | Payment processing | ⬜ Planned |

---

## 🏗 Architecture

```mermaid
sequenceDiagram
    autonumber
    actor C as 📱 Caller
    participant V as Vapi Platform
    participant F as FastAPI Server
    participant A as Acuity (Mock)
    participant T as Twilio

    C->>V: Inbound call
    Note over V: Deepgram (STT) → GPT-4o (LLM) → ElevenLabs (TTS)
    V->>C: Natural voice response

    rect rgba(59, 130, 246, 0.08)
        Note right of V: Tool execution
        V->>F: POST /api/vapi-tools
        F->>A: check_availability / create_booking
        A-->>F: Structured result
        F-->>V: JSON response
    end

    V->>C: Speaks result to caller

    rect rgba(16, 185, 129, 0.08)
        Note right of F: On booking success
        F->>T: Send SMS via api/sms.py
        T-->>C: 💬 SMS confirmation
    end
```

---

## 🛠 Tech Stack

| Layer | Technology | Role |
| :--- | :--- | :--- |
| **Voice Orchestration** | [Vapi](https://vapi.ai) | Call handling, tool dispatch, conversation management |
| **LLM** | GPT-4o *(fallback: Claude 3.5 Sonnet)* | Reasoning and response generation |
| **Text-to-Speech** | [ElevenLabs](https://elevenlabs.io) Turbo v2.5 | Rachel voice synthesis |
| **Speech-to-Text** | [Deepgram](https://deepgram.com) Nova-2 | Real-time transcription |
| **Backend** | [FastAPI](https://fastapi.tiangolo.com) + Uvicorn | Webhook server & tool execution |
| **SMS** | [Twilio](https://twilio.com) | Booking confirmation messages |
| **Calendar** | Acuity Scheduling *(mocked)* | Availability & booking management |
| **Frontend** | Next.js / React / TypeScript | Embedded demo voice widget |
| **Runtime** | Python 3.11+ | Server environment |

---

## 📁 Project Structure

```
ai-receptionist/
├── api/                                # FastAPI webhook server
│   ├── main.py                         # Entrypoint — routing & tool dispatch
│   ├── acuity.py                       # Acuity Scheduling integration (mocked)
│   ├── sms.py                          # Twilio SMS confirmation helper
│   └── __init__.py
│
├── vapi/                               # Vapi assistant definition
│   ├── assistant_config.json           # Full assistant schema (tools, model, voice)
│   └── system_prompt.txt               # Amara's personality & instruction prompt
│
├── website/                            # Frontend component
│   └── voice-receptionist/
│       ├── VoiceReceptionist.tsx        # React voice widget component
│       └── VoiceReceptionist.module.css # Component styles
│
├── context/                            # Reference documentation
│   ├── AI_Voice_Receptionist_PRD.md    # Product requirements document
│   └── CLEAR_SKIN_BRAND.md             # Brand identity & tone guidelines
│
├── .env.example                        # Environment variable template
├── requirements.txt                    # Python dependencies
├── start.bat                           # One-click Windows launcher
├── test_api.py                         # API integration tests
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

| Requirement | Purpose |
| :--- | :--- |
| **Python 3.11+** | Runtime environment |
| [Vapi](https://vapi.ai) account | Voice AI platform & assistant hosting |
| [Twilio](https://twilio.com) account | SMS-capable phone number for confirmations |
| Public URL (e.g. [ngrok](https://ngrok.com)) | Expose local server for Vapi webhook calls |

### 1 — Clone & Install

```bash
git clone https://github.com/Protagonist01/ai-voice-receptionist.git
cd ai-voice-receptionist

# Create virtual environment
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # macOS / Linux

# Install dependencies
pip install -r requirements.txt
```

### 2 — Configure Environment

```bash
copy .env.example .env        # Windows
# cp .env.example .env        # macOS / Linux
```

Then populate `.env` with your credentials:

| Variable | Required | Description |
| :--- | :---: | :--- |
| `TWILIO_ACCOUNT_SID` | ✅ | Twilio Account SID (`AC...`) |
| `TWILIO_AUTH_TOKEN` | ✅ | Twilio Auth Token |
| `TWILIO_PHONE_NUMBER` | ✅ | SMS-capable number in E.164 format (`+447700900123`) |
| `VAPI_API_KEY` | ✅ | Vapi private API key |
| `VAPI_WEBHOOK_SECRET` | ✅ | Shared secret for webhook authentication |
| `VAPI_ALLOW_INSECURE_WEBHOOKS` | — | Set `true` for local dev only (bypasses auth) |
| `ACUITY_USER_ID` | — | Acuity User ID *(unused in mock mode)* |
| `ACUITY_API_KEY` | — | Acuity API Key *(unused in mock mode)* |

> [!WARNING]
> Never commit `.env` to source control. It is already listed in `.gitignore`.

### 3 — Run the Server

**Option A — Direct launch:**

```bash
python api/main.py
```

**Option B — One-click Windows launcher:**

```bash
start.bat
```

The server starts on `http://0.0.0.0:8000` with hot-reload enabled.

### 4 — Expose to Vapi

In a second terminal, create a public tunnel:

```bash
ngrok http 8000
```

Copy the HTTPS URL and set your Vapi webhook to: `https://xxxx.ngrok-free.app/api/vapi-tools`

### 5 — Verify

```bash
# Health check
curl http://localhost:8000/health

# Run integration tests
python test_api.py
```

---

## ⚙️ Vapi Configuration

### Setting Up the Assistant

The assistant definition lives in [`vapi/assistant_config.json`](./vapi/assistant_config.json). Before importing:

1. **Paste the system prompt** — replace `{{SYSTEM_PROMPT}}` with the contents of [`vapi/system_prompt.txt`](./vapi/system_prompt.txt)
2. **Set the webhook URL** — replace `{{YOUR_WEBHOOK_URL}}` with your public HTTPS endpoint
3. **Set the webhook secret** — replace `{{YOUR_WEBHOOK_SECRET}}` with the same value as `VAPI_WEBHOOK_SECRET` in `.env`

Import the JSON via your Vapi dashboard under **Create Assistant → Import JSON**.

<details>
<summary><strong>Key Assistant Parameters</strong></summary>

| Parameter | Value |
| :--- | :--- |
| LLM | `gpt-4o` *(fallback: Claude 3.5 Sonnet)* |
| Temperature | `0.7` |
| Voice | ElevenLabs — Rachel (`21m00Tcm4TlvDq8ikWAM`) |
| Voice Model | `eleven_turbo_v2_5` |
| Transcriber | Deepgram Nova-2 |
| Max Duration | 10 minutes |
| Silence Timeout | 30 seconds |

</details>

### Webhook Events

The server processes all incoming Vapi events at `POST /api/vapi-tools`:

| Event | Handling |
| :--- | :--- |
| `tool-calls` | Dispatches to `check_availability` or `create_booking` |
| `function-call` | Legacy format — handled identically |
| `end-of-call-report` | Logs call summary, duration, and extracted data |
| `status-update` | Logs call state transitions |
| `hang` | Logs clean disconnects |

---

## 🔌 API Reference

### `GET /health`

Returns server liveness status.

```json
{
  "status": "healthy",
  "service": "Clear Skin VAPI Webhook",
  "timestamp": "2026-06-30T12:00:00.000000"
}
```

---

### `POST /api/vapi-tools`

Main Vapi webhook endpoint. Requires `Authorization: Bearer <VAPI_WEBHOOK_SECRET>`.

---

### Tool: `check_availability`

Check open appointment slots for a treatment.

**Parameters:**

| Name | Type | Required | Description |
| :--- | :---: | :---: | :--- |
| `appointment_type_id` | `string` | ✅ | Treatment identifier (see table below) |
| `date` | `string` | ✅ | Date in `YYYY-MM-DD` format |
| `location` | `string` | — | `london` · `dubai` · `lagos` *(default: `london`)* |

<details>
<summary><strong>Treatment ID Reference</strong></summary>

| Treatment | ID |
| :--- | :--- |
| Skin Analysis | `skin_analysis` |
| Clinical Facial | `clinical_facial` |
| Volume Treatment | `volume_treatment` |
| Expression Reset | `expression_reset` |
| Laser Renewal | `laser_renewal` |
| HydraRevive | `hydrarevive` |
| BioRevive | `biorevive` |
| Light Therapy | `light_therapy` |

</details>

<details>
<summary><strong>Example Response</strong></summary>

```json
{
  "available_slots": [
    { "time": "09:15 AM", "datetime": "2026-04-08T09:15:00" },
    { "time": "02:30 PM", "datetime": "2026-04-08T14:30:00" }
  ],
  "message": "We have 2 available slots for Clinical Facial on Tuesday, 08 April."
}
```

</details>

---

### Tool: `create_booking`

Finalize an appointment booking and trigger SMS confirmation.

**Parameters:**

| Name | Type | Required | Description |
| :--- | :---: | :---: | :--- |
| `appointment_type_id` | `string` | ✅ | Treatment identifier |
| `datetime` | `string` | ✅ | ISO 8601 datetime (`2026-04-08T14:30:00`) |
| `first_name` | `string` | ✅ | Caller's first name |
| `last_name` | `string` | ✅ | Caller's last name |
| `phone` | `string` | ✅ | Phone number *(auto-captured from Caller ID)* |
| `email` | `string` | — | Email address |
| `location` | `string` | — | Clinic location *(default: `london`)* |

<details>
<summary><strong>Example Response</strong></summary>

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

</details>

---

## 💬 SMS Confirmations

After each successful booking, Twilio sends a branded SMS containing:

- Personalized greeting with the client's name
- Treatment name, date, and time
- Clinic address for the booked location
- 50% deposit reminder
- Cancellation policy

> [!NOTE]
> SMS is designed to fail gracefully — if Twilio credentials are missing or invalid, the booking still succeeds and the error is logged. The voice experience continues uninterrupted.

---

## 🧪 Demo Mode

The [`api/acuity.py`](./api/acuity.py) module is a **mock** of the Acuity Scheduling API, providing realistic behavior without a paid Acuity account:

| Behavior | Detail |
| :--- | :--- |
| **Weekday slots** | Returns 3 available time slots |
| **Saturday slots** | Returns 2 available time slots |
| **Sundays** | Returns "closed" |
| **Simulated latency** | 0.8s for availability, 1.2s for bookings |
| **Booking IDs** | Generated as `mock_<timestamp>` — not persisted |

> [!TIP]
> To go live, replace the mock functions in `acuity.py` with authenticated calls to the [Acuity Scheduling API](https://developers.acuityscheduling.com/).

---

## 🌐 Deployment

The server is a standard ASGI application deployable on **Railway**, **Render**, **Fly.io**, or any VPS.

```bash
uvicorn api.main:app --host 0.0.0.0 --port 8000
```

Set all variables from [Environment Setup](#2--configure-environment) in your hosting platform's dashboard.

Configure `GET /health` as your platform's health check endpoint.

> [!IMPORTANT]
> After deploying, update the `serverUrl` in your Vapi assistant configuration to point to your production HTTPS domain.

---

## ⚠️ Limitations & Known Gaps

| Area | Detail |
| :--- | :--- |
| **Booking persistence** | Mock bookings are ephemeral — swap `acuity.py` for real API calls + database for production |
| **Cancellations** | Handled conversationally by the LLM but no calendar API action is triggered |
| **Inbound SMS** | Outbound confirmations only — no two-way messaging |
| **Payments** | Deposit is communicated verbally; no Stripe/payment integration |
| **Multi-location calendars** | Location-aware open/closed logic exists, but slots are static mock data |
| **HIPAA** | `hipaaEnabled: false` in Vapi config — do not handle PHI without a compliance review |

---

<div align="center">

Built with [Vapi](https://vapi.ai) · [ElevenLabs](https://elevenlabs.io) · [Deepgram](https://deepgram.com) · [Twilio](https://twilio.com) · [FastAPI](https://fastapi.tiangolo.com)

</div>
