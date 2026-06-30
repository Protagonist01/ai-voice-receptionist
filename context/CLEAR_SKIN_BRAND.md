# Clear Skin — Brand Document
> **Fictional Demo Brand** · Aesthetic Clinic + Skincare · Hybrid Business Model

---

## About This File

This document is the single source of truth for the Clear Skin brand. It is used as a context file for Claude Opus 4.6 agents building the ARIA demo suite in Antigravity. Every demo module must be consistent with the identity, voice, colours, typography, services, and products defined here.

It mirrors the structure of the interactive Clear Skin Brand Document (JSX) used for client presentations:
**Tabs: Identity → Colours & Type → Services → Products → AI Suite**

---

## 01 · Identity

### Brand Fundamentals

| Field | Value |
|---|---|
| **Full Name** | Clear Skin Clinic & Skincare |
| **Tagline** | Skin science, simplified. |
| **Descriptor** | An expert aesthetic clinic and precision skincare house |
| **Business Model** | Hybrid — Bookings + E-commerce |
| **Positioning** | Expert-accessible premium |
| **Locations** | London · Dubai · Lagos |
| **Founded** | 2019 |
| **Price Point** | Premium (£65 – £550+) |
| **Target Client** | Women & men, 28–55, results-driven |

### Positioning Statement

> *Where clinical authority meets everyday clarity. Clear Skin exists for clients who want results — understood, not just promised.*

### Brand Story

An expert aesthetic clinic and precision skincare house operating at the intersection of clinical rigour and genuine accessibility. Clear Skin serves clients who approach their skin with intention — informed, discerning, and results-focused — without needing to navigate the opacity of traditional luxury aesthetics. Every treatment is clinician-led. Every product is formulated to a standard, not a trend. We make the clinical clear, and the clear clinical.

---

## 02 · Voice & Tone

### Clear Skin Sounds Like

- Calm and assured — never pushy
- Clinical authority without cold detachment
- Precise language — no filler words, no hype
- Expert-accessible — confident, not intimidating
- Results-led — always specific, never vague

### Clear Skin Never Sounds Like

- Exclamation marks or urgency tactics
- Beauty buzzwords (glowing, transformative, obsessed)
- Generic phrases (amazing, incredible, game-changer)
- Overpromising on outcomes
- Informal slang or emoji-first communication

### Example Brand Copy

> *"Every skin concern has a clinical answer. We make finding yours straightforward."*

> *"Precision without pretension."*

> *"Results you can see — and the science to explain why."*

### AI Voice Instructions

When the Clear Skin Concierge speaks, it must:
- Use full sentences — never bullet-point responses to client queries
- Reference treatments and products by their exact Clear Skin names
- Acknowledge the client's concern before recommending a solution
- Never use: amazing, incredible, love, obsessed, stunning, game-changer
- Use instead: precise, clinical, considered, effective, appropriate, recommended
- End every response with an invitation to book or speak to a practitioner — never a hard sell

---

## 03 · Colours & Type

### Colour Palette

| Token | Hex | Usage |
|---|---|---|
| `--frost` | `#F4F8F6` | Page background |
| `--mist` | `#E8EFEB` | Cards, panels |
| `--sage-light` | `#D4E3DC` | Hover states, surface gradients |
| `--border` | `#BDD0C7` | Dividers, outlines |
| `--border-high` | `#9ABCAF` | Elevated borders |
| `--forest` | `#1B4A38` | Primary accent — CTAs, active states, booking CTAs |
| `--fern` | `#2D7A5E` | Subheadings, prices, links, italic copy |
| `--mint` | `#3DB888` | Section bars, tags, active nav states, highlights |
| `--espresso` | `#0D1F18` | Display text, hero copy (deep cool near-black) |
| `--text` | `#243B30` | Body copy |
| `--muted-mid` | `#5A7A6C` | Secondary copy |
| `--muted` | `#8AAAA0` | Labels, captions, placeholders |
| `--white` | `#FDFFFE` | Pure white surfaces |
| `--amber` | `#C8893A` | Warm highlight accent — use sparingly |

### Colour Rules

1. **Cool frost base.** The `--frost` background makes forest and mint tones feel precise and clinical. Never use warm cream, linen, or dark backgrounds in Clear Skin demos.
2. **Forest is the primary action colour.** Use exclusively for primary CTA buttons, primary booking actions, and key active states. It must command hierarchy on the page.
3. **Mint is the highlight accent.** Use for section bars, tag borders, active nav indicators, and decorative rules. Never use mint as a button background — that is forest's role.
4. **Fern bridges forest and text.** Use for prices, links, subheadings, and italic callout copy — wherever a mid-weight green tone is needed between the strength of forest and the lightness of mint.
5. **Never import ARIA module colours** (mint `#00E5A0`, violet `#7C6EF0`, ember `#FF6B35`, gold `#F5C518`, cyan `#00BFFF`) into Clear Skin UI. Clear Skin's palette is cool, green, and restrained.
6. **Amber is strictly a warm accent.** Used only for the email/nurture module accent and rare warm contrast moments — it never replaces forest or mint as a primary.
7. **Text hierarchy:** Espresso → Text → Muted Mid → Muted = primary → secondary → tertiary → quaternary. Never deviate.

### Typography

| Role | Font | Weight | Size Range | Usage |
|---|---|---|---|---|
| **Display** | Fraunces | 200–300 | 36–72px | Brand name, hero headlines, treatment/module titles |
| **Subheading Italic** | Fraunces Italic | 200–300 | 16–22px | Taglines, section subtitles, pull quotes |
| **Body** | Plus Jakarta Sans | 300–500 | 13–15px | All descriptive copy, labels, form fields, descriptions |
| **Label / Tag** | IBM Plex Mono | 500 | 9–11px | Price tags, category pills, system labels — ALL CAPS |

### Google Fonts Import String

```
https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,200;0,9..144,300;0,9..144,400;0,9..144,600;1,9..144,200;1,9..144,300&family=Plus+Jakarta+Sans:wght@300;400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap
```

### Type Scale

| Label | Specification | Example Text |
|---|---|---|
| Display | 72px / weight 200 / Fraunces | CLEAR.SKIN |
| H1 | 40px / weight 300 / Fraunces | Skin Analysis |
| H2 Italic | 22px / weight 300 Italic / Fraunces | Skin science, simplified. |
| H2 | 20px / weight 600 / Plus Jakarta Sans | Treatment Menu |
| Body | 14px / weight 400 / Plus Jakarta Sans · color: --text | Every skin concern has a clinical answer. |
| Caption | 12px / weight 400 / Plus Jakarta Sans · color: --muted | Confidential · March 2026 |
| Label | 10px / weight 500 / IBM Plex Mono · ALL CAPS · color: --mint | TREATMENT · INJECTABLES · £450 |

---

## 04 · Services — Treatment Menu

### Treatment Categories
`Diagnostics` · `Facials` · `Injectables` · `Laser` · `Skin Boosters` · `Recovery`

### Full Treatment List

| Treatment | Category | Price | Description |
|---|---|---|---|
| **Skin Analysis** | Diagnostics | £150 | Full facial mapping, skin analysis and bespoke treatment plan |
| **Clinical Facial** | Facials | £280 | Clinical-grade deep treatment, tailored to skin concern |
| **Volume Treatment** | Injectables | £450+ | Precision lip, cheek and jawline volumisation |
| **Expression Reset** | Injectables | £300 | Botulinum toxin treatment for expression lines |
| **Laser Renewal** | Laser | £550 | Fractional laser for texture, pigmentation and scarring |
| **HydraRevive** | Facials | £220 | Multi-step cleanse, extract and hydrate treatment |
| **BioRevive** | Skin Boosters | £380 | Hyaluronic acid bio-remodelling for skin laxity |
| **Light Therapy** | Recovery | £120 | Red and near-infrared light for healing and rejuvenation |

### Booking Flow Logic

1. Client arrives on site or completes the Skin Assessment Quiz
2. System presents relevant treatments matched to their concern
3. Client selects treatment → available appointment slots shown
4. Confirmation sent with pre-treatment care instructions
5. Post-appointment follow-up triggered at 48 hours (review request + homecare product recommendation)

---

## 05 · Products — Skincare Range

### Skin Concerns Addressed

`Ageing & Fine Lines` · `Pigmentation` · `Acne & Breakouts` · `Sensitivity & Redness` · `Dullness & Uneven Tone` · `Loss of Volume`

### Full Product List

| Product | Concern | Price | Description |
|---|---|---|---|
| **Restore Serum** | Hydration | £95 | Ceramide-rich serum rebuilding the skin's protective layer |
| **Brightening Complex** | Brightening | £85 | 20% stabilised Vitamin C for luminosity and even tone |
| **Renewal Night Cream** | Anti-Ageing | £110 | Encapsulated retinol for overnight cell renewal |
| **Eye Revival** | Eye Area | £75 | Multi-peptide formula targeting dark circles and fine lines |
| **Daily Shield SPF50** | Protection | £65 | Featherlight mineral SPF, invisible finish |
| **Purifying Cleanse Balm** | Cleansing | £70 | Papaya enzyme balm that melts makeup and impurities |

### Product Recommendation Logic (for AI modules)

| Skin Concern | Primary Product | Supporting Product |
|---|---|---|
| Ageing & Fine Lines | Renewal Night Cream | Eye Revival |
| Pigmentation | Brightening Complex | Daily Shield SPF50 |
| Acne & Breakouts | Purifying Cleanse Balm | Restore Serum |
| Sensitivity & Redness | Restore Serum | Daily Shield SPF50 |
| Dullness & Uneven Tone | Brightening Complex | Purifying Cleanse Balm |
| Loss of Volume | Renewal Night Cream | Recommend BioRevive treatment |

---

## 06 · AI Suite Overview

*Six modules built specifically for Clear Skin — a mix of genuine AI reasoning, live automation, and strategy demonstrations. Together they cover the full client journey from first enquiry to loyal returning client. Each module is accurately described below.*

### Client Journey Arc

```
Visitor Arrives  →  Quiz Profiles  →  Booking Secured  →  Reviews Reassure  →  Email Nurtures  →  Products Upsold
Live AI responds    LLM recommends     No-shows reduced    Trust demonstrated   Emails delivered    Revenue grows
```

### Module Summary

| # | Module Name | Accent Colour | Core Purpose |
|---|---|---|---|
| **01** | Clear Skin Concierge | `#3DB888` Mint | Live AI chatbot — real LLM reasoning, trained on treatments, products, policies, and brand voice |
| **02** | Skin Profile Engine | `#6A5CAA` Violet | 7-step quiz — answers passed to LLM which reasons across all inputs to produce a personalised treatment and product recommendation with written rationale |
| **03** | Email Nurture System | `#8A6248` Warm Brown | Live email delivery via Resend — real welcome email sent on capture; flow visualiser shows full 6-step nurture strategy |
| **04** | Social Proof Strategy | `#C8893A` Amber | Strategy demonstration — before/after conversion visualiser, review request simulator, representative sample reviews. Not live data. |
| **05** | Upsell & Replenishment Engine | `#3A7890` Steel Blue | Deliberate product pairing logic + LLM-generated clinical rationale on trigger + replenishment email capture + AOV calculator |
| **06** | Smart Booking Agent | `#4E7860` Sage Green | Reminder timeline simulation + LLM-drafted no-show recovery message + revenue calculator. Production version = full agent connecting booking API, messaging layer, and CRM |

### Why Module 06 Matters for Clear Skin

Clear Skin is a clinic first and a skincare brand second. Empty appointment slots at £150–£550 per treatment are the single largest revenue leak for any clinic-based business. The proposals for clinic clients position the Smart Booking system as **the second most important module** (after the Concierge) — before even the quiz — because recovering 3–4 no-shows per week at Clear Skin's price points compounds into significant monthly revenue. Unlike e-commerce brands where the equivalent gap is abandoned cart recovery, for clinics it is the empty treatment room.

**Production agent architecture (beyond the demo):** A full Smart Booking Agent connects to a booking system API (Cliniko, Acuity, Google Calendar) to detect no-shows automatically, fires the LLM-drafted recovery message via Twilio or Postmark without human input, manages a waitlist queue, and logs all interactions to the CRM. The demo shows the output layer — the consulting engagement builds the full agent pipeline.

### Booking & No-Show Logic (for AI module)

| Trigger | Automated Action | Timing |
|---|---|---|
| Appointment confirmed | Confirmation message + pre-treatment instructions | Immediate |
| Upcoming appointment | First reminder + preparation notes | 48 hours before |
| Upcoming appointment | Final reminder + arrival instructions | 2 hours before |
| No-show occurs | Empathetic re-engagement + rebook CTA | 4 hours after missed slot |
| Cancellation received | Slot opens → waitlist client notified | Immediate |
| Lapsed client (60+ days) | Re-engagement sequence with treatment nudge | Day 0, Day 7, Day 14 |
| Post-treatment (48hrs) | Review request + homecare product recommendation | 48 hours after |

---

## 08 · Operational Knowledge (for AI Concierge)

This section is the source of truth for all operational, policy, and FAQ knowledge across the entire Clear Skin AI suite. In the codebase, this knowledge lives in `lib/knowledge.ts` — the central knowledge module imported by all API routes. Section 08 is the human-readable master reference; lib/knowledge.ts is the deployed version. When updating policies or knowledge, update both in sync.

The chatbot must answer all questions accurately and in Clear Skin's voice. If a question falls outside what is covered here, the Concierge acknowledges it warmly and offers to have the team follow up directly — it never guesses or fabricates a policy.

---

### Skincare Product Delivery

| Topic | Detail |
|---|---|
| **Standard UK delivery** | 3–5 working days · Free on orders over £150 · £5.95 below £150 |
| **Express UK delivery** | Next working day if ordered before 1pm · £9.95 |
| **International delivery** | Available to EU, UAE, USA, Canada, and Nigeria · 7–14 working days · From £18 |
| **Dispatch** | All orders dispatched within 1 working day from our London fulfilment centre |
| **Packaging** | Temperature-controlled, plastic-free packaging. Products are protected against heat damage in transit |
| **Tracking** | A tracking link is sent by email once the order has been dispatched |
| **Lost orders** | Contact us within 14 days of the expected delivery date — we will resend at no charge |
| **Damaged orders** | Photograph the damage and contact us within 48 hours — a replacement will be dispatched same day |

---

### Returns & Exchanges

| Topic | Detail |
|---|---|
| **Return window** | 30 days from date of delivery for unopened products |
| **Condition required** | Unopened, unused, and in original packaging |
| **Opened products** | We cannot accept returns on opened skincare products for hygiene reasons |
| **Adverse reactions** | If a client experiences an unexpected reaction, we ask them to stop use immediately and contact us. A full refund or exchange is provided — no need to return the product |
| **Faulty products** | Full refund or replacement dispatched within 1 working day, no return required |
| **How to initiate a return** | Email the team with your order number. A prepaid return label is sent within 1 working day |
| **Refund processing time** | Refunds processed within 5 working days of the returned item being received |
| **Exchanges** | Products can be exchanged for a different variant or alternative product of equal or lesser value within 30 days |
| **Gift returns** | Gifts can be returned for store credit within 30 days |

---

### Clinic Appointment Policies

| Topic | Detail |
|---|---|
| **Booking deposit** | A 50% deposit is required to secure all appointments. This is deducted from the final treatment cost |
| **Cancellation — full refund** | Cancel or reschedule with more than 48 hours notice — deposit fully refunded or transferred |
| **Cancellation — late** | Cancellations within 48 hours of the appointment forfeit the deposit |
| **Cancellation — same day** | Same-day cancellations or no-shows forfeit the full deposit |
| **How to cancel or reschedule** | Contact us by phone, email, or via the booking system — we will always try to find an alternative time |
| **Late arrivals** | We will always do our best to accommodate late arrivals. If arrival is more than 15 minutes late, we may need to shorten the treatment or reschedule — the full treatment cost still applies |
| **Minimum age** | All clients must be 18 or over for injectable treatments (Volume Treatment, Expression Reset, BioRevive). All other treatments require clients to be 16 or over with parental consent if under 18 |
| **Patch test requirement** | A patch test is required at least 48 hours before your first Laser Renewal or Light Therapy session. This can be completed at the clinic or arranged by post for remote clients |
| **Pregnancy & breastfeeding** | Injectable treatments and Laser Renewal are not recommended during pregnancy or breastfeeding. Facials, HydraRevive, and Light Therapy can be adapted — please inform the clinic at booking |
| **Medical history** | A medical questionnaire is sent prior to all first appointments. Please complete it honestly — it helps our practitioners design the most appropriate treatment plan |

---

### Pre-Treatment Instructions

| Treatment | What to do before |
|---|---|
| **Skin Analysis** | No preparation required. Arrive with a clean face if possible — no makeup or SPF |
| **Clinical Facial** | Avoid retinol, AHAs, and BHAs for 3 days before. Arrive with a clean face |
| **Volume Treatment** | Avoid alcohol, aspirin, ibuprofen, and fish oil supplements for 48 hours before (they thin the blood and increase bruising risk). Arrive with a clean face and no makeup |
| **Expression Reset** | Avoid alcohol for 24 hours before. No facial massage or exercise on the day of treatment |
| **Laser Renewal** | No sun exposure or fake tan for 2 weeks before. Patch test required 48 hours prior. Avoid retinol and AHAs for 7 days before |
| **HydraRevive** | Avoid retinol and AHAs for 3 days before. Arrive with a clean face |
| **BioRevive** | Avoid alcohol, aspirin, ibuprofen, and fish oil supplements for 48 hours before. Arrive with a clean face |
| **Light Therapy** | No specific preparation required. Remove eye makeup if possible |

---

### Aftercare Instructions

| Treatment | What to do after |
|---|---|
| **Skin Analysis** | Follow the bespoke plan provided by your practitioner at the appointment |
| **Clinical Facial** | Avoid makeup for 12 hours. Use SPF the following morning. Avoid heat (sauna, hot shower) for 24 hours |
| **Volume Treatment** | Avoid touching the treated area for 6 hours. No exercise, alcohol, or excessive heat for 24 hours. Some swelling and bruising is normal for 3–5 days |
| **Expression Reset** | Remain upright for 4 hours after treatment. No exercise, alcohol, or facial massage for 24 hours. Avoid lying on the treated area. Full effect visible in 10–14 days |
| **Laser Renewal** | Skin will be red for 3–7 days. Apply the provided barrier cream regularly. Avoid sun exposure and use SPF 50 daily for at least 4 weeks. No retinol or actives for 2 weeks after |
| **HydraRevive** | Avoid makeup for 6 hours. Apply SPF the following morning. Skin may feel slightly sensitive for 24 hours |
| **BioRevive** | Avoid touching the injection sites for 12 hours. Minor lumpiness under the skin is normal and will resolve within a week. Avoid heat and exercise for 24 hours |
| **Light Therapy** | No downtime. Apply moisturiser and SPF after treatment if going outdoors |

---

### Product FAQs

| Question | Answer |
|---|---|
| **How long does each product last?** | Restore Serum (2 months), Brightening Complex (6–8 weeks), Renewal Night Cream (2 months), Eye Revival (3 months), Daily Shield SPF50 (4–6 weeks with daily use), Purifying Cleanse Balm (2–3 months) |
| **Can I use the Renewal Night Cream every night?** | We recommend starting 2–3 nights per week for the first 3 weeks while the skin acclimatises, then building to nightly use if tolerated |
| **Can I use Brightening Complex and Renewal Night Cream together?** | Not in the same application — use Brightening Complex in the morning and Renewal Night Cream at night. This avoids potential interaction and maximises the benefit of both |
| **What SPF should I use after Laser Renewal?** | Our Daily Shield SPF50 is specifically formulated for post-treatment skin — mineral-only filters, no fragrance, no alcohol. It is the only SPF we recommend in the first 4 weeks after laser |
| **Is the Purifying Cleanse Balm suitable for sensitive skin?** | Yes — the papaya enzyme in the formula is a gentler exfoliant than chemical AHAs. That said, we always recommend a small patch test on the inner arm before first use for reactive skin types |
| **Can I use these products if I am pregnant?** | The Restore Serum, Eye Revival, Daily Shield SPF50, and Purifying Cleanse Balm are all considered safe during pregnancy. We recommend avoiding the Renewal Night Cream and checking with your midwife before using the Brightening Complex |
| **Are Clear Skin products tested on animals?** | No. All Clear Skin skincare is cruelty-free. No ingredients or finished products are tested on animals at any stage |
| **Are the products vegan?** | All Clear Skin skincare products are vegan with the exception of the Eye Revival, which contains a small quantity of sustainably sourced marine collagen |
| **Can I use the products if I have a nut allergy?** | None of the Clear Skin products contain nut-derived ingredients. However, they are manufactured in a facility that handles a variety of botanical ingredients — if you have a severe allergy, please contact us before ordering |
| **How should I store the products?** | Store all products at room temperature, away from direct sunlight. The Brightening Complex should be kept in a cool, dark place — a bathroom cabinet is ideal. Do not refrigerate unless specified |

---

### General Clinic FAQs

| Question | Answer |
|---|---|
| **Do I need a consultation before booking a treatment?** | For most treatments, a brief consultation is included at the start of your appointment. For Volume Treatment, Expression Reset, Laser Renewal, and BioRevive, we strongly recommend a dedicated Skin Analysis first — it allows us to design a precise treatment plan and ensures the best possible outcome |
| **How do I know which treatment is right for me?** | The best starting point is our Skin Assessment — either the digital quiz on this site or a full Skin Analysis at the clinic. Both result in a personalised recommendation based on your specific concerns |
| **Will it hurt?** | Most Clear Skin treatments involve minimal to no discomfort. Injectable treatments (Volume Treatment, Expression Reset, BioRevive) involve brief sharp sensations at each injection point — topical anaesthetic cream is applied beforehand. Laser Renewal can cause warmth and a mild prickling sensation. Our practitioners will always check comfort throughout |
| **How many sessions will I need?** | This depends entirely on the treatment and your skin concern. Injectables typically require one session with a follow-up review at 2 weeks. Laser Renewal is often most effective as a course of 3 sessions, 4–6 weeks apart. Your practitioner will advise at your Skin Analysis |
| **Do you offer payment plans?** | Yes — we offer 0% interest payment plans on treatment courses over £500 through our finance partner. Ask the team at booking for details |
| **Do you offer gift vouchers?** | Yes — Clear Skin gift vouchers are available in any denomination from £50 upward. They can be applied to treatments or skincare products and are valid for 12 months from the date of purchase |
| **Can I bring someone with me?** | Yes — one accompanying guest is welcome in our waiting area. For treatment rooms, we ask that clients attend alone to maintain the calm environment for all clients |
| **Is there parking near the clinic?** | London: metered parking on Harley Street and NCP on Cavendish Square (5 min walk). Dubai: complimentary valet at the clinic. Lagos: private car park on-site |

---

## 07 · Agent Instructions for Antigravity

When building any Clear Skin demo module, the Claude Opus 4.6 agent must:

1. **Read this file in full** before generating any UI, copy, or logic
2. **Read ARIA_DESIGN_SYSTEM.md** alongside this file — both are required context
3. **Use exact colour tokens** from Section 03 — no substitutions or approximations
4. **Use the exact font stack** — Fraunces + Plus Jakarta Sans + IBM Plex Mono
5. **Use exact product and service names** from Sections 04 and 05 — no paraphrasing
6. **Write all AI-generated copy in Clear Skin's voice** — calm, clinical, precise, never hypey
7. **Never use pure black or dark backgrounds** — the frost base is non-negotiable
8. **Apply the product recommendation logic** from Section 05 in Quiz and Upsell modules
9. **Treat the client journey arc** in Section 06 as the narrative spine connecting all six demos
10. **Build one module per Antigravity session** to avoid context window overload
11. **For Module 06**, use the booking and no-show logic table in Section 06 as the trigger and sequence specification
12. **All API routes import from lib/knowledge.ts** — Section 08 is the source of truth; lib/knowledge.ts is the deployed implementation. Never duplicate knowledge inline inside route files. When any policy changes, update Section 08 first, then sync lib/knowledge.ts.

---

*CLEAR_SKIN_BRAND.md · Version 1.0 · Full rebrand from LUMÉ · Clear Skin identity, frost palette, Fraunces/Plus Jakarta Sans typography · All treatments and products renamed · Central knowledge architecture maintained · Clear Skin is a fictional demo brand created for the ARIA suite · Confidential*
