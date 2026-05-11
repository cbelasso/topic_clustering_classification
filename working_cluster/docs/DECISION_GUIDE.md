# Decision Guide: How to Classify

**Purpose:** Step-by-step guide for classifying comments into the 5 working clusters

---

## Quick Decision Tree

```
Does it evaluate PRODUCTS/SERVICES (not conference)?
├─ YES → PRODUCTS & SERVICES
│   ├─ Positive → Praise
│   ├─ Negative → Complaints
│   ├─ Buy intent → Intent to Buy
│   └─ Leave intent → Intent to Leave
│
Does it evaluate TECHNICAL INFRASTRUCTURE?
├─ YES → TECHNOLOGY & TOOLS
│   ├─ Software/app → Application/Software
│   ├─ Equipment → Technological Tools
│   └─ Network → Wi-Fi
│
Does it evaluate EVENT OPERATIONS/MANAGEMENT?
├─ YES → CONFERENCE OPERATIONS
│   ├─ Overall event → Conference
│   ├─ Sign-up process → Conference Registration
│   ├─ Schedule/agenda → Conference Scheduling
│   ├─ Communications → Messaging & Awareness
│   └─ Exhibition space → TechZone
│
Does it evaluate PHYSICAL ENVIRONMENT/HOSPITALITY?
├─ YES → VENUE & HOSPITALITY
│   ├─ Building → Conference Venue
│   ├─ Lodging → Hotel
│   ├─ Food/drinks → Food/Beverages
│   └─ City/destination → Location (City)
│
Does it evaluate INDIVIDUALS/ROLES?
└─ YES → PEOPLE
    ├─ Session leader → Speakers/Presenters
    ├─ Advisor/expert → Experts/Consultants
    ├─ Employee/volunteer → Staff
    ├─ Peer/attendee → Participants/Attendees
    └─ Unclear role → Unspecified Person
```

---

## Disambiguation Rules

### 1. Speakers/Presenters vs Experts/Consultants

**Question:** What role is being evaluated?

| If Comment Evaluates... | Classification |
|---|---|
| Session leader role (presentation, clarity, engagement) | **Speakers/Presenters** |
| Advisory role (knowledge, helpfulness, guidance) | **Experts/Consultants** |
| Both equally | Use primary emphasis; default to **Experts/Consultants** |

**Examples:**

| Comment | Why | Classification |
|---|---|---|
| "The presenter explained complex concepts clearly" | Presentation quality | Speakers/Presenters |
| "The consultant was extremely knowledgeable and helpful" | Advisory quality | Experts/Consultants |
| "The expert gave a great presentation and was very knowledgeable" | Both, but primary: expertise | Experts/Consultants |

### 2. Conference Venue vs Location (City)

**Question:** What aspect of the physical environment?

| If Comment Evaluates... | Classification |
|---|---|
| Building facility (layout, comfort, accessibility, quality) | **Conference Venue** |
| City as destination (vibe, attractions, culture, walkability) | **Location (City)** |
| Both | Use primary emphasis |

**Examples:**

| Comment | Why | Classification |
|---|---|---|
| "The venue was spacious and well-organized" | Facility quality | Conference Venue |
| "The city was vibrant with great restaurants nearby" | City/destination appeal | Location (City) |
| "Beautiful venue in a vibrant city" | Both; primary: city appeal | Location (City) |

### 3. Application/Software vs Products & Services

**Question:** Is it the conference event tool or a commercial product?

| If Evaluating... | Classification |
|---|---|
| Conference event app/software | **Technology & Tools** → Application/Software |
| Commercial product (Blue, MTM, etc.) | **Products & Services** |

**Examples:**

| Comment | Why | Classification |
|---|---|---|
| "The conference app is easy to use" | Event app | Technology & Tools |
| "The Blue software has intuitive features" | Commercial product | Products & Services |

### 4. TechZone vs Technology & Tools

**Question:** Is it the exhibition space or the technical equipment?

| If Evaluating... | Classification |
|---|---|
| TechZone as a managed conference space/experience | **Conference Operations** → TechZone |
| Technical reliability of equipment/demos in TechZone | **Technology & Tools** |

**Examples:**

| Comment | Why | Classification |
|---|---|---|
| "TechZone was well-organized and engaging" | Exhibition space experience | Conference Operations / TechZone |
| "The software demos in TechZone had lag issues" | Technical reliability | Technology & Tools |
| "TechZone felt crowded" | Space management | Conference Operations / TechZone |

### 5. Messaging & Awareness vs Learning & Content

**Question:** Is it operational communication or educational content?

| If Comment Is About... | Classification |
|---|---|
| Event announcements, updates, logistics info | **Conference Operations** → Messaging & Awareness |
| Educational content, training materials, learning | **(Learning & Content — parked)** |

**Examples:**

| Comment | Why | Classification |
|---|---|---|
| "Pre-conference announcements were clear" | Operational communication | Conference Operations / Messaging & Awareness |
| "The workshop materials were excellent" | Educational content | NOT in working clusters |

---

## Multi-Topic Comments

**If a comment spans multiple topics, score all that apply:**

```
"The venue was beautiful and the staff was incredibly helpful."
→ Conference Venue (physical space)
→ Staff (people evaluation)

"The Wi-Fi was spotty but the overall conference was great."
→ Wi-Fi (technology)
→ Conference (operations)
```

**Dont force a single label.** Comments can legitimately address multiple dimensions.

---

## Edge Cases

### "The location/venue was great"

Ambiguous. Ask: What specific aspect?
- If facilities: **Conference Venue**
- If city destination: **Location (City)**
- If both equal: **Score both**

### "The customer service reps at the conference were helpful"

This is about **Staff** (conference employees), not **Experts/Consultants**.  
Staff = employees/volunteers evaluating in their support role

### "I loved the conference and learned so much"

Two topics:
- "Loved the conference" → **Conference** (operations)
- "Learned so much" → **(Learning & Content — parked)** — NOT in working clusters

**Only score the conference aspect.**

### "The presentation was amazing but too technical"

Two aspects of Speakers/Presenters:
- "Amazing" → positive on engagement/clarity
- "Too technical" → feedback on content/level

Still: **Speakers/Presenters** (one topic, two dimensional feedback)

---

## Regression Checklist

When implementing classification:

- [ ] Comments about **products/offerings** → Products & Services (not conference ops)
- [ ] Comments about **conference app** → Technology & Tools (not Products)
- [ ] Comments about **TechZone experience** → Conference Operations (not Technology)
- [ ] Comments about **operational announcements** → Messaging & Awareness (not Learning)
- [ ] Comments about **facility/building** → Conference Venue (not Location)
- [ ] Comments about **city destination** → Location (City) (not Venue)
- [ ] Comments about **presentation quality** → Speakers/Presenters (not Experts)
- [ ] Comments about **expert guidance** → Experts/Consultants (not Speakers)

---

## Quick Lookup by Keyword

### Products & Services
Keywords: *product, service, feature, pricing, quality, support, helpful, responsive*

### Technology & Tools
Keywords: *app, software, Wi-Fi, network, connection, equipment, projector, tool, technical*

### Conference Operations
Keywords: *conference, registration, schedule, agenda, messaging, announcement, TechZone, organized, management*

### Venue & Hospitality
Keywords: *venue, building, facility, layout, hotel, lodging, food, catering, meal, city, location*

### People
Keywords: *speaker, presenter, expert, consultant, staff, team, attendee, participant, person*

