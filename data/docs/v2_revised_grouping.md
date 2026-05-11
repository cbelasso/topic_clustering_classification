# V2: Revised Clustering — Foundation

**Date:** 2026-05-01
**Status:** Foundation locked — edge cases parked for later
**Based on:** v1 + critical analysis of original hierarchical config + lessons from v2/v3 refactor and old_world

## What Changed from V1

The original hierarchical config gave us a validated starting point, but two of its top-level groupings were organizationally convenient rather than semantically clean:

- **"Event Experience & Technology"** bundled conference operations, technical infrastructure, and personal impact outcomes — three unrelated things that will produce wide, unfocused prompts
- **"Personal Impact & Outcomes"** was buried inside the above for no clear semantic reason
- **Social Events** and **Gained Knowledge/Expertise** have ambiguous placement — parked as edge cases

V2 splits that confused grouping and gives every cluster a clear, defensible semantic boundary.

---

## Foundation Clusters (8)

### 1. Products & Services
**Boundary:** Feedback about the company's products/services — explicitly NOT conference experience.

Topics:
- Complaints of Products and/or Services
- Praise of Products and/or Services
- Intent to Buy Products and/or Services
- Intent to Leave Products and/or Services

Why this works:
- The original config already had this right
- Zero ambiguity about what belongs here — all 4 topics have explicit product/service scope
- Exclusion rules in each topic already say "exclude conference-related topics"
- Clean separation from everything else

---

### 2. Learning & Content
**Boundary:** How knowledge is delivered, structured, and received at the conference.

Topics:
- Session/Workshop
- Session/Workshop Presentations
- Demonstrations
- Panel Discussions
- Open Discussions
- Knowledge Sharing
- Topics/Subjects
- Resources/Materials
- Collaborative Learning
- Content
- Learning Methods

Why this works:
- All about "what was taught and how" — the educational dimension
- The original config had these under "Learning Experience" — validated structure
- Internally the original organized these as 3 sub-groups (Collaborative Learning, Content, Learning Methods) — useful for human reading but not needed in prompts
- Note: Gained Knowledge/Expertise is a learning *outcome* but is parked as an edge case for now

---

### 3. Conference Operations
**Boundary:** Organizational execution of the event — how the conference was run and managed.

Topics:
- Conference
- Conference Registration
- Conference Scheduling
- Messaging & Awareness
- TechZone

Why this works:
- All evaluated from the lens of "did the organizers do their job well?"
- The original config had these under "Event Experience" — a good sub-grouping
- Distinct from Technology (which is infrastructure) and Learning (which is content)
- TechZone belongs here because it's a conference-organized space, not a technology evaluation

---

### 4. Technology & Tools
**Boundary:** Technical infrastructure used at the conference — evaluated for functionality and reliability.

Topics:
- Application/Software
- Technological Tools
- Wi-Fi

Why this works:
- All 3 share the same attribute set (Accessibility, Availability, Functionality, Usefulness)
- Distinct from Conference Operations — attendees evaluate tech on its own terms
- Distinct from Learning — tools are infrastructure, not content
- The original config had these cleanly grouped under "Technology"

---

### 5. Community & Social
**Boundary:** The relational and social fabric of the conference.

Topics:
- Community
- Community Social Interactions
- Networking

Why this works:
- All about peer relationships and the sense of belonging
- Distinct from People (which evaluates individuals) and Learning (which is content-driven)
- The original config had these under "Community Social Interactions"
- Note: Social Events has ambiguous placement — parked as edge case for now

---

### 6. People
**Boundary:** Evaluation of specific individuals or groups present at the conference.

Topics:
- Speakers/Presenters
- Experts/Consultants
- Staff
- Participants/Attendees
- Unspecified Person

Why this works:
- All evaluated on the same dimensions: Availability, Demeanor, Expertise, Professionalism, etc.
- Distinct from Community & Social (which is about the group experience, not individuals)
- Distinct from Learning (which is about what was taught, not who taught it)
- Original config had this group exactly right

---

### 7. Venue & Hospitality
**Boundary:** Physical environment, comfort, and the tangible hospitality experience.

Topics:
- Conference Venue
- Hotel
- Food/Beverages
- Location (City)

Why this works:
- All about physical spaces and comforts
- The original config had this cluster exactly right under "Venue & Hospitality"
- Clean separation from Technology (which is infrastructure) and Operations (which is management)
- Note: Social Events shares some physical attributes with this cluster — parked as edge case

---

### 8. Personal Impact
**Boundary:** Individual-level outcomes — how the conference changed or affected the attendee.

Topics:
- Emotional Impact
- Mindset Shift
- Personal Impact & Outcomes

Why this works:
- These are outcomes, not activities — fundamentally different nature
- The original config buried these under "Event Experience & Technology" — a clear organizational mistake
- Distinct from Learning (what was taught) and Community (social interactions)
- Currently have no attributes — may need development later

---

## Summary Table

| Cluster | Topics | Notes |
|---|---|---|
| Products & Services | 4 | Clean, validated |
| Learning & Content | 11 | Validated, 3 internal sub-groups |
| Conference Operations | 5 | Split from original "Event Experience & Technology" |
| Technology & Tools | 3 | Split from original "Event Experience & Technology" |
| Community & Social | 3 | Validated, Social Events parked |
| People | 5 | Validated |
| Venue & Hospitality | 4 | Validated |
| Personal Impact | 3 | Rescued from "Event Experience & Technology" |
| **Total** | **38** | |

---

## Edge Cases — Parked for Later

These topics have ambiguous placement and will be handled with more scrutiny:

| Topic | Why Ambiguous |
|---|---|
| Social Events | Has physical attributes (Cost, Cleanliness, Safety) like Venue, but is clearly a social/community activity |
| Gained Knowledge/Expertise | Is a learning *outcome*, but whether it belongs in Learning & Content or Personal Impact needs careful thought |

---

## Next Steps

1. Review this structure — does each cluster boundary feel defensible?
2. For each cluster, identify the hardest disambiguation case (what topic would most likely be confused with a neighbor?)
3. Once clusters are locked — start building prompt templates
4. Revisit edge cases with focused examples
