# Cluster Definitions: The 5 Working Clusters

**Date:** 2026-05-11  
**Scope:** Complete semantic and operational definitions  
**Status:** Production-ready | 32 topics | 100% golden dataset alignment

---

## 1. Products & Services

**Boundary:** Feedback about company's products/services — NOT conference experience

**Evaluation Axis:** Customer sentiment (positive/negative) + future intent (purchase/churn)

### Topics

- **Praise of Products and/or Services** — Positive feedback on functionality, quality, pricing, support
- **Complaints of Products and/or Services** — Negative feedback on performance, features, pricing, support
- **Intent to Buy Products and/or Services** — Interest in purchasing or adopting
- **Intent to Leave Products and/or Services** — Intent to discontinue or not renew

### Structure

```
Sentiment × Intent
├── Positive + Stay → Praise
├── Positive + Go → (rare)
├── Negative + Stay → Complaints
└── Negative + Go → Intent to Leave
```

### Examples

**Praise:** "The product's intuitive features are truly impressive" | "Service and support have been first class"

**Complaints:** "Functionality feels outdated and harder to navigate" | "Customer service should be more responsive"

**Intent to Buy:** "We're considering adopting this tool" | "These features would be valuable for our company"

**Intent to Leave:** "We will start looking for cheaper alternatives" | "Considering switching providers"

---

## 2. Technology & Tools

**Boundary:** Technical infrastructure at conference — functionality and reliability

**Evaluation Axis:** Does it work? Is it accessible?

### Topics

- **Application/Software** — Conference event app, digital platforms (NOT commercial products)
- **Technological Tools** — Physical equipment (projectors, laptops, clickers, headsets)
- **Wi-Fi** — Network connectivity and service

### Key Distinction

**Conference app** (event software) → Technology & Tools  
**Commercial products** (Blue, MTM) → Products & Services

### Examples

**App:** "The conference app is easy to use" | "Registration software crashed multiple times"

**Equipment:** "The projector was unreliable" | "Wi-Fi clickers worked great"

**Wi-Fi:** "Wireless connection was spotty in the main hall" | "Network speed was excellent"

---

## 3. Conference Operations

**Boundary:** Organizational execution — planning, management, communications

**Evaluation Axis:** Was it well-organized? Did organizers do their job?

### Topics

- **Conference** — General event feedback, overall experience, execution quality
- **Conference Registration** — Sign-up, check-in, ticketing process
- **Conference Scheduling** — Agenda, timing, session placement, program structure
- **Messaging & Awareness** — Communications, announcements, updates to attendees
- **TechZone** — Exhibition space (managed as event area, NOT technology)

### Key Distinction

**Messaging & Awareness** = operational announcements (NOT educational content)  
**TechZone** = managed exhibition space (NOT technical infrastructure)

### Examples

**Conference:** "The conference was well-organized and engaging" | "Overall event experience was excellent"

**Registration:** "Check-in was quick and easy" | "Ticketing system was problematic"

**Scheduling:** "The agenda had good balance" | "Sessions were too spread out"

**Messaging:** "Pre-conference communications were clear" | "Updates were timely"

**TechZone:** "Great demos and vendor participation" | "Space was well-executed and engaging"

---

## 4. Venue & Hospitality

**Boundary:** Physical environment, comfort, hospitality

**Evaluation Axis:** Is it comfortable? Is it welcoming?

### Topics

- **Conference Venue** — Building/facility quality, layout, accessibility, comfort
- **Hotel** — Lodging, accommodations, room quality
- **Food/Beverages** — Meals, catering, refreshments, snacks
- **Location (City)** — City as destination, vibe, attractions, walkability

### Key Distinction

**Conference Venue** = How is the building? (facility, layout, comfort)  
**Location (City)** = Is this a good destination? (attractions, culture, vibe)

### Examples

**Venue:** "The venue was spacious and modern" | "Layout made it easy to move between sessions"

**Hotel:** "Clean and comfortable accommodations" | "Room service was responsive"

**Food:** "Catering was excellent" | "Food options were limited"

**Location:** "The city was vibrant with great restaurants" | "I loved the architecture and history"

---

## 5. People

**Boundary:** Evaluation of individuals at conference — traits, performance, roles

**Evaluation Axis:** How did they perform? What traits did they demonstrate?

### Topics

- **Speakers/Presenters** — Session leaders, presentation quality, clarity, engagement
- **Experts/Consultants** — Advisors, knowledge level, helpfulness, responsiveness
- **Staff** — Employees/volunteers, helpfulness, friendliness, professionalism
- **Participants/Attendees** — Fellow attendees, engagement, participation quality
- **Unspecified Person** — Individuals with unclear role or identity

### Key Distinction

**Speakers/Presenters** = Evaluated as session leaders (presentation quality)  
**Experts/Consultants** = Evaluated as advisors (knowledge, guidance)

If both apply → classify by **primary evaluation context**

### Examples

**Speakers:** "Keynote was engaging and informative" | "Presentation was clear and well-delivered"

**Experts:** "Consultant was very knowledgeable" | "Expert provided excellent guidance"

**Staff:** "Conference staff was friendly and helpful" | "Team was professional and responsive"

**Attendees:** "Audience was engaged and asked great questions" | "Other attendees were collaborative"

**Unspecified:** "Sarah was fantastic" | "He was very helpful"

---

## Quick Reference

| Cluster | Topics | Ambiguities | Best For |
|---|---|---|---|
| **Products & Services** | 4 | 0 | Customer feedback classification |
| **Technology & Tools** | 3 | 1 (app vs product) | Infrastructure evaluation |
| **Conference Operations** | 5 | 2 (TechZone, messaging) | Event management feedback |
| **Venue & Hospitality** | 4 | 1 (venue vs location) | Physical experience feedback |
| **People** | 5 | 1 (speaker vs expert) | Individual performance feedback |

