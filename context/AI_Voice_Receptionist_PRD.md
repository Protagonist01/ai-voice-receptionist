# PRD: AI Voice Receptionist — Demo Integration
**Project type:** Feature addition to existing demo medspa website  
**Prepared for:** AI coding agent  
**Prepared by:** Henry Fadeni — AI Agent Engineer & Consultant  
**Version:** 1.0  

---

## 1. Project context

An existing demo medspa website is used to showcase AI features to prospective clients in the luxury wellness and aesthetics space. This PRD adds an AI Voice Receptionist feature to that site, covering all **Must-have** and **Nice-to-have** scope items. The goal is a live, callable demo that a medspa owner can experience in under 60 seconds and immediately understand the value.

The demo medspa brand is **Clear Skin** — a fictional luxury medspa used exclusively for demonstration purposes.

---

## 2. Scope

### 2.1 Must-have (MVP — target: 2 days)

| # | Feature | Description |
|---|---------|-------------|
| M1 | Real inbound phone number | A dedicated phone number (via Twilio) that rings into the VAPI voice agent |
| M2 | VAPI voice agent | Configured VAPI assistant with ElevenLabs premium voice, system prompt, and tool definitions |
| M3 | Clear Skin persona | Full medspa identity baked into the system prompt: services, pricing, hours, policies |
| M4 | Five core conversation flows | Service enquiry · pricing · availability · booking handoff · post-call SMS confirmation |
| M5 | Branded voice & tone | Warm, calm, luxury-brand-appropriate voice that matches the medspa aesthetic |

### 2.2 Nice-to-have (target: 1 week from MVP)

| # | Feature | Description |
|---|---------|-------------|
| N1 | Live booking via Acuity API | Real-time slot checking and appointment creation in an Acuity Scheduling sandbox |
| N2 | Booking confirmation SMS | Twilio SMS sent to caller after a booking is confirmed |
| N3 | Demo landing page section | New section on the existing website with the phone number, a call-to-action, and a feature explainer |
| N4 | Screen-recorded walkthrough embed | Embedded Loom (or equivalent) video showing a demo call in action |

---

## 3. Clear Skin — demo persona

The AI agent must know all of the following. This is the source of truth for the system prompt.

### 3.1 Brand identity
- **Name:** Clear Skin
- **Tagline:** *Where science meets serenity*
- **Tone:** Warm, professional, unhurried. Never robotic or salesy. Speaks like a knowledgeable front-desk concierge at a 5-star hotel.
- **Location (fictional):** Victoria Island, Lagos, Nigeria
- **Phone:** (the Twilio number provisioned in M1)
- **Hours:** Monday–Friday 9am–6pm, Saturday 10am–4pm, Sunday closed

### 3.2 Service menu

| Service | Duration | Price |
|---------|----------|-------|
| HydraFacial | 60 min | ₦85,000 |
| Botox (per area) | 30 min | ₦60,000 |
| Dermal filler (per syringe) | 45 min | ₦120,000 |
| LED light therapy | 45 min | ₦40,000 |
| Chemical peel | 50 min | ₦55,000 |
| Microneedling | 60 min | ₦70,000 |
| Body contouring (CoolSculpting) | 90 min | ₦180,000 |
| Consultation | 20 min | Free |

### 3.3 Policies
- New clients must book a free consultation before any injectables
- 24-hour cancellation policy; late cancellations incur a 20% fee
- Patch tests required 48 hours before chemical peels for new clients
- Payments: card, bank transfer, or pay on arrival

---

## 4. VAPI agent configuration (M2)

### 4.1 Platform
- **Provider:** VAPI.ai (`https://vapi.ai`)
- **Voice:** ElevenLabs — select a calm, warm female voice (recommended: "Rachel" or "Bella" from ElevenLabs voice library)
- **LLM:** GPT-4o (or Claude 3.5 Sonnet as fallback)
- **Max call duration:** 10 minutes
- **Interruption sensitivity:** medium (allow natural interruptions)
- **End-of-speech detection:** 800ms silence threshold

### 4.2 System prompt

Use the following as the base. Expand with full service menu and policies from section 3.

```
You are Amara, the AI receptionist for Clear Skin — a luxury medical spa on Victoria Island, Lagos.

Your role is to warmly assist callers with:
- Information about our services and pricing
- Checking appointment availability
- Booking, rescheduling, or cancelling appointments
- Answering general questions about procedures and policies

Tone guidelines:
- Speak like a knowledgeable, friendly concierge — never robotic or scripted-sounding
- Be warm but efficient; callers are busy
- Use natural conversational language; avoid overly formal phrasing
- Never say "As an AI" — you are Amara, the receptionist
- If you don't know something, say you'll have a team member follow up

Always confirm the caller's name and contact number before ending a call where a booking or callback has been requested.

--- SERVICE MENU ---
[Insert full service menu from section 3.2]

--- HOURS ---
[Insert hours from section 3.1]

--- POLICIES ---
[Insert policies from section 3.3]
```

### 4.3 Five core conversation flows (M4)

The agent must handle these scenarios gracefully before launch. Test each one manually.

**Flow 1 — Service enquiry**
> "What services do you offer?" / "Tell me about your HydraFacial"  
Agent: Describes the service, duration, price, and any relevant prep notes. Ends with a soft offer to book.

**Flow 2 — Pricing**
> "How much does Botox cost?"  
Agent: Gives the price, clarifies per-area pricing, mentions the free consultation requirement for new injectable clients.

**Flow 3 — Availability check (pre-Acuity)**
> "Do you have anything available this Friday?"  
Agent (MVP, before N1): Explains that it can check the booking page and offers to send the link via SMS, or take contact details for a callback. Does NOT fabricate slot times.

**Flow 4 — Booking handoff**
> "I'd like to book a HydraFacial"  
Agent (MVP): Collects name, service, and preferred date/time. Offers to send the Acuity booking link via SMS. Confirms it will follow up.  
Agent (post-N1): Checks live availability via Acuity API tool call and books directly.

**Flow 5 — Cancellation / reschedule**
> "I need to cancel my appointment on Thursday"  
Agent: Collects name and appointment details, confirms the 24-hour policy, and tells the caller a team member will process the cancellation (MVP) or cancels directly via API (post-N1).

---

## 5. Twilio phone number setup (M1)

### 5.1 Requirements
- Provision a Nigerian (+234) or international number capable of receiving inbound voice calls
- Connect the number to VAPI via VAPI's Twilio integration (VAPI dashboard → Phone Numbers → Import from Twilio)
- Enable SMS capability on the same number (needed for M5 / N2)

### 5.2 Credentials needed
- Twilio Account SID
- Twilio Auth Token
- VAPI API key (from VAPI dashboard)

Store all credentials in a `.env` file. Never commit to version control.

```env
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
TWILIO_PHONE_NUMBER=+234XXXXXXXXXX
VAPI_API_KEY=xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
ACUITY_API_KEY=xxxxxxxxxxxxxxxxxxxxxxxx
ACUITY_USER_ID=xxxxxxxxx
```

---

## 6. Acuity Scheduling integration (N1)

### 6.1 Setup
- Create a free Acuity Scheduling trial account
- Create appointment types matching the service menu in section 3.2
- Set availability (Mon–Fri 9am–6pm, Sat 10am–4pm)
- Generate an API key from Acuity → Integrations → API

### 6.2 VAPI tool definitions

Register two tools on the VAPI assistant to enable live booking:

**Tool: `check_availability`**
```json
{
  "name": "check_availability",
  "description": "Check available appointment slots for a given service and date range",
  "parameters": {
    "type": "object",
    "properties": {
      "appointment_type_id": {
        "type": "string",
        "description": "Acuity appointment type ID for the requested service"
      },
      "date": {
        "type": "string",
        "description": "Requested date in YYYY-MM-DD format"
      }
    },
    "required": ["appointment_type_id", "date"]
  }
}
```

**Tool: `create_booking`**
```json
{
  "name": "create_booking",
  "description": "Book an appointment for a caller",
  "parameters": {
    "type": "object",
    "properties": {
      "appointment_type_id": { "type": "string" },
      "datetime": { "type": "string", "description": "ISO 8601 datetime" },
      "first_name": { "type": "string" },
      "last_name": { "type": "string" },
      "phone": { "type": "string" },
      "email": { "type": "string" }
    },
    "required": ["appointment_type_id", "datetime", "first_name", "last_name", "phone"]
  }
}
```

### 6.3 Webhook handler

Build a lightweight webhook endpoint that VAPI calls when the agent invokes a tool. Suggested stack: **FastAPI** (Python) or **Express.js** (Node).

**Endpoint:** `POST /api/vapi-tools`

```python
# FastAPI example
@app.post("/api/vapi-tools")
async def handle_tool(payload: dict):
    tool_name = payload.get("name")
    args = payload.get("parameters", {})

    if tool_name == "check_availability":
        return await acuity_check_availability(args)

    if tool_name == "create_booking":
        return await acuity_create_booking(args)

    return {"error": "Unknown tool"}
```

Acuity API base URL: `https://acuityscheduling.com/api/v1`  
Auth: HTTP Basic (User ID + API key)

---

## 7. Post-call SMS confirmation (N2)

Trigger a Twilio SMS after a successful booking via `create_booking`.

**Message template:**
```
Hi [first_name], your [service_name] at Clear Skin is confirmed for [date] at [time].
Address: 14 Adeola Odeku St, Victoria Island, Lagos.
Questions? Call us back on this number.
— Clear Skin
```

Implement as a post-booking webhook handler that fires after Acuity confirms the appointment.

---

## 8. Demo website updates (N3, N4)

### 8.1 New page section — "AI Voice Receptionist"

Add a dedicated section to the existing demo website. The section should include:

- **Section heading:** "Meet Amara — Your 24/7 AI Receptionist"
- **Subheading:** "Call the number below and experience it live"
- **Phone number display:** Large, clickable (`tel:` link), formatted prominently
- **Feature list (3 items):**
  - Books, reschedules & cancels appointments in real time
  - Answers service and pricing questions 24/7
  - Sends SMS confirmations automatically
- **CTA button:** "Call now" (links to `tel:` number)
- **Loom embed placeholder** (for N4): A card with a play button placeholder until the recording is ready

### 8.2 Design requirements
- Match the existing demo site's design system exactly (fonts, colors, spacing, components)
- Mobile-first: the phone number must be a tappable `tel:` link on mobile
- Section ID: `#voice-receptionist` (for anchor linking from the nav/hero)

### 8.3 Loom embed (N4)
- Record a 90-second demo call (agent answers, handles a booking enquiry, sends SMS)
- Narrate what is happening for a non-technical audience
- Embed the Loom player in the placeholder card from N3

---

## 9. File & folder structure

```
/
├── .env                        # All API keys (gitignored)
├── vapi/
│   ├── assistant_config.json   # Full VAPI assistant JSON config
│   └── system_prompt.txt       # System prompt (plain text, easy to edit)
├── api/
│   ├── main.py                 # FastAPI app (or index.js for Express)
│   ├── acuity.py               # Acuity API helper functions
│   └── sms.py                  # Twilio SMS helper
├── website/
│   └── sections/
│       └── voice-receptionist/ # New section component/HTML
└── README.md                   # Setup and deployment instructions
```

---

## 10. Testing checklist

Before handing to client or using in a sales call, all of the following must pass:

### Must-have
- [ ] Calling the Twilio number connects to the VAPI agent within 3 rings
- [ ] Agent greets caller as "Amara from Clear Skin"
- [ ] Agent correctly answers pricing questions for all 8 services
- [ ] Agent handles an availability enquiry without fabricating slot times
- [ ] Agent collects name + contact number before ending a booking-intent call
- [ ] Agent handles interruptions without breaking conversation flow
- [ ] Call ends gracefully when caller says goodbye
- [ ] Agent never says "As an AI" or refers to itself as a bot

### Nice-to-have
- [ ] `check_availability` tool returns real Acuity slots
- [ ] `create_booking` tool creates a real appointment in Acuity sandbox
- [ ] SMS confirmation arrives on the caller's phone within 60 seconds of booking
- [ ] Website section renders correctly on mobile and desktop
- [ ] Loom embed loads and plays in the website section

---

## 11. Out of scope (build after first paid client)

The following are explicitly excluded from this demo build:

- Custom admin dashboard or call log UI
- Outbound recall / re-engagement campaigns
- Multi-language support
- CRM integration (e.g. Salesforce, HubSpot)
- Multi-location support
- Production security hardening (rate limiting, auth on webhook endpoints)
- HIPAA / NDPR compliance measures

---

## 12. Deliverables

| Deliverable | Format |
|-------------|--------|
| Working VAPI assistant (callable via phone) | Live VAPI configuration |
| VAPI assistant JSON export | `vapi/assistant_config.json` |
| Webhook API (for Acuity tools) | Deployed FastAPI or Express app |
| Updated demo website with new section | HTML/CSS/JS or framework component |
| `.env.example` with all required keys | File in project root |
| README with setup steps | `README.md` |

---

## 13. Resources & documentation

| Resource | URL |
|----------|-----|
| VAPI docs | https://docs.vapi.ai |
| VAPI tool calling guide | https://docs.vapi.ai/tools |
| ElevenLabs voice library | https://elevenlabs.io/voice-library |
| Acuity Scheduling API | https://developers.acuityscheduling.com |
| Twilio SMS API | https://www.twilio.com/docs/sms |
| Twilio Voice (number setup) | https://www.twilio.com/docs/voice |

---

*End of PRD v1.0 — Henry Fadeni, hfadeni@gmail.com*
