# Cluster Ambiguities Addendum

**Date:** 2026-05-11  
**Status:** Addresses 3 undocumented ambiguities in the 5 complete (100%-aligned) clusters  
**Purpose:** Clarify boundary cases that arise during classification of the golden dataset

---

## 1. Speakers/Presenters vs Experts/Consultants → **PRIMARY ROLE WINS**

**Context:** Both topics describe individuals evaluated on professional traits (expertise, clarity, demeanor). The ambiguity: a consultant who gives a presentation occupies both roles.

**Rule:** Classify based on **primary evaluation context**. Ask: "What role is the comment evaluating them in?"

### Decision Tree

- **If the comment evaluates them AS a session leader** (presentation quality, clarity of explanation, engagement with audience, session content)
  → **Speakers/Presenters**
  - Examples:
    - "The keynote presentation was engaging and well-delivered"
    - "The presenter explained complex concepts clearly"
    - "I disliked the presentation style"

- **If the comment evaluates them AS an expert/advisor** (knowledge level, helpfulness with problem-solving, responsiveness, expertise in a domain)
  → **Experts/Consultants**
  - Examples:
    - "The consultant was extremely knowledgeable and helped us understand the feature"
    - "The expert answered all our questions thoroughly"
    - "They provided excellent guidance on implementation"

- **If both roles are equally present** (e.g., "The consultant gave a great presentation and was very knowledgeable")
  → **Classify the primary emphasis** based on sentence weight/repetition
  - If presentation quality is the main point: Speakers/Presenters
  - If expertise/helpfulness is the main point: Experts/Consultants
  - Default to **Experts/Consultants** if truly ambiguous (as advisory role is broader than presentation role)

### Distinction Summary

| Axis | Speakers/Presenters | Experts/Consultants |
|---|---|---|
| **Evaluated as** | Session leader | Advisor/expert |
| **Traits** | Clarity, engagement, presentation skills | Knowledge, responsiveness, guidance quality |
| **Context** | "Gave a presentation" | "Provided expert advice" |
| **Role duration** | Event-specific (the session) | Ongoing or situational (advising) |

---

## 2. Conference Venue vs Location (City) → **FACILITY vs DESTINATION CHOICE**

**Context:** Both topics are about the physical environment and geography. The ambiguity: someone might say "the location was great" meaning both city and building.

**Rule:** Distinguish by **what aspect of the physical environment** the comment evaluates.

### Decision Tree

- **If the comment evaluates the CONFERENCE BUILDING/FACILITY itself** (room quality, accessibility, layout, cleanliness, comfort, facilities)
  → **Conference Venue**
  - Examples:
    - "The conference venue was spacious and well-organized"
    - "The building had excellent Wi-Fi and comfortable seating"
    - "The venue layout made it hard to navigate between sessions"
    - "The conference center was clean and modern"

- **If the comment evaluates the CITY/GEOGRAPHIC SETTING** (destination appeal, city vibe, things to do, walkability, culture, architecture, nightlife, travel distance)
  → **Location (City)**
  - Examples:
    - "The city was vibrant and full of things to do"
    - "I loved the architecture and historical feel of the location"
    - "The city was easy to navigate and walkable"
    - "Great choice of location for attracting diverse attendees"

- **If both venue and location are mentioned** (e.g., "The venue in Singapore was fantastic")
  → **Classify separately if possible**, but if forced to choose:
  - If facility/building quality is the primary evaluation: **Conference Venue**
  - If city/destination choice is the primary evaluation: **Location (City)**
  - If truly both equal emphasis: **Score both** (this is a valid multi-label case)

### Distinction Summary

| Axis | Conference Venue | Location (City) |
|---|---|---|
| **Evaluates** | The specific building/facility | The city as a destination |
| **Focus** | Infrastructure, layout, comfort, accessibility | Vibe, culture, attractions, walkability |
| **Question** | "Is the conference building suitable?" | "Is this city a good conference destination?" |
| **Examples** | Room quality, temperature, A/V, chairs | Restaurants, museums, nightlife, public transit |

---

## 3. TechZone → Conference Operations, NOT Technology & Tools

**Context:** The "Tech" prefix in "TechZone" creates a strong semantic pull toward Technology & Tools, but it is semantically an operations concept.

**Rule:** TechZone is an **exhibition space organized by the conference**—a managed event area, not technical infrastructure.

### Why This Matters

The boundary is **who manages it** and **what it is evaluated on**:

- **Technology & Tools** = evaluates technical infrastructure on *functionality and reliability*
  - "The Wi-Fi was slow"
  - "The app crashed"
  - "The projector didn't work"

- **Conference Operations / TechZone** = evaluates a *conference-managed space* on *execution and organization*
  - "The TechZone was well-organized"
  - "There were good demos in TechZone"
  - "TechZone felt crowded"
  - "I learned a lot exploring the TechZone"

### Decision Tree

- **If evaluating the technical reliability/functionality of equipment or software**
  → **Technology & Tools** (even if mentioned in TechZone context)
  - "The software demos in TechZone had lag issues" → Technology & Tools (laggy software)

- **If evaluating the TechZone space/experience as an organized conference area**
  → **Conference Operations / TechZone**
  - "The TechZone was well-executed and engaging" → TechZone (as a managed space)
  - "TechZone was too crowded" → TechZone (space management)
  - "I enjoyed exploring the vendors in TechZone" → TechZone (the curated space)

### Key Principle

**The "Tech" prefix is a naming artifact, not an axis of classification.** TechZone is classified by *who organized it* (the conference) and *what's being evaluated* (the experience of the managed space), not by the presence of technology.

---

## Testing These Rules

### Example Comments

1. **"Sarah's presentation was excellent and she clearly knew the product inside-out."**
   - Both presentation quality (Speaker) and expertise (Expert) present
   - Primary emphasis: presentation quality → **Speakers/Presenters**

2. **"Our Customer Success Manager was incredibly helpful in troubleshooting our implementation."**
   - Evaluates advisory/guidance quality → **Experts/Consultants**

3. **"The venue in Barcelona was beautiful with great architecture and amazing restaurants nearby."**
   - Both venue (building) and location (city) aspects
   - Primary: city/destination appeal → **Location (City)**

4. **"The conference building had poor acoustics and the rooms were too small."**
   - Facility quality → **Conference Venue**

5. **"The TechZone demos were impressive but some had technical glitches."**
   - Primary: overall TechZone experience as a space → **TechZone (Conference Operations)**
   - Secondary note: technical glitches could be flagged separately if detailed

6. **"The Wi-Fi in the TechZone area was spotty."**
   - Evaluating technical reliability → **Wi-Fi (Technology & Tools)**

---

## Regression Checklist

When testing classification on the golden dataset, verify:

- [ ] Comments evaluating someone's *presentation skills* → Speakers/Presenters (not Experts)
- [ ] Comments evaluating someone's *expertise/knowledge* → Experts/Consultants (not Speakers)
- [ ] Comments about the *conference building quality* → Conference Venue (not Location)
- [ ] Comments about the *city as a destination* → Location (City) (not Venue)
- [ ] Comments about TechZone as an *organized space experience* → TechZone (not Technology & Tools)
- [ ] Comments about *technical failures in TechZone* → Technology & Tools (Wi-Fi, equipment, software)

