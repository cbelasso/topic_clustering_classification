# V3: Cluster Definitions

**Date:** 2026-05-04
**Status:** Draft — under review
**Based on:** V2 revised grouping + reference prompt patterns from classification_v2 and classification_v3

This document defines each cluster (the abstract category used for prompting), the sub-groupings within it, and the topics that belong to each sub-group. The format mirrors how subcategory and element-level prompts are structured in the reference implementations.

---

## 1. Products & Services

Feedback about the company's products and services — explicitly not about the conference experience itself. Covers positive/negative impressions, functional complaints, and purchase or churn signals.

### Positive Product Feedback
Praise and positive impressions of products or services.
Context elements under this sub-group:
- **Praise of Products and/or Services**: Positive feedback about products or services of a given company.
  - Keywords: great, love, excellent, impressive, intuitive, valuable
  - Examples: "the product's intuitive features are truly impressive", "I LOVE WORKING WITH THIS PRODUCT AND TEAM", "service and support have been 1st class"

### Negative Product Feedback
Complaints and negative impressions of products or services.
Context elements under this sub-group:
- **Complaints of Products and/or Services**: Negative feedback about a company's products or services.
  - Keywords: poor, bad, unintuitive, overpriced, issue, problem, frustrating, not useful
  - Examples: "functionality feels outdated and harder to navigate", "customer service should be more responsive", "we need a direct line of communication when there is an issue"

### Purchase Intent
Expressions of interest in adopting or continuing to use products or services.
Context elements under this sub-group:
- **Intent to Buy Products and/or Services**: Captures expressions of interest in purchasing or adopting products or services.
  - Keywords: buy, purchase, adopt, subscribe, interested, considering, recommend, renewal
  - Examples: "we are not yet 100% convinced but can be swayed", "features would be useful for our company", "interest in adopting our new product"

### Churn Risk
Statements indicating intent to discontinue or not renew products or services.
Context elements under this sub-group:
- **Intent to Leave Products and/or Services**: Captures statements indicating intent to discontinue or not renew.
  - Keywords: leave, cancel, not renew, switch, stop using, churn
  - Examples: "price is increasingly difficult to justify and we will start looking for cheaper alternatives", "considering switching providers due to recent service issues"

---

## 2. Learning & Content

Feedback about how knowledge is delivered, structured, and received at the conference — the educational dimension. Covers session formats, content quality, and the learning process itself.

### Session Formats & Delivery
Feedback about the specific formats used to deliver content and how well they were executed.
Context elements under this sub-group:
- **Session/Workshop**: General feedback on sessions or workshops as a format.
  - Keywords: session, workshop, training
  - Examples: "the workshop was my favorite", "sessions this year were great", "please look into the workshops given by NAME"

- **Session/Workshop Presentations**: General comments on presentations as a delivery vehicle.
  - Keywords: presentations, presentation session, keynote presentation
  - Examples: "keynote presentations were great", "all session presentations were excellent", "I disliked almost all presentations"

- **Demonstrations**: General comments related to demonstration sessions.
  - Keywords: demonstration, demo, showcase
  - Examples: "demos were very useful for learning new techniques", "some demonstrations were too fast to follow", "nearly every demo was interactive"

- **Panel Discussions**: Broad feedback on panel discussions.
  - Keywords: panel, panel discussion
  - Examples: "panel discussions were great", "the panelist discussions were horrible", "consider changing up discussions with guest panelists"

- **Open Discussions**: General comments about open discussion or Q&A sessions.
  - Keywords: discussion, dialogue, conversation, forum, Q&A session
  - Examples: "the discussions were excellent", "ability to bounce ideas off each other", "open discussions weren't my favorite"

### Content & Topics
Feedback about what was covered — the subjects, materials, and information presented.
Context elements under this sub-group:
- **Topics/Subjects**: Comments focused on an explicitly mentioned topic or subject, or use the words "topic", "subject", or "content".
  - Keywords: topic, subject, theme, content, name of topic, name of subject
  - Examples: "everyone loves content surrounding customer satisfaction", "every topic covered was excellent", "the focus for this year's conference was appropriate given the times"

- **Content**: Remarks on content, information, resources, and materials in general.
  - Keywords: content, topic, subject, information, resources, material, documents, handouts, notes
  - Examples: "all topics presented were relevant to our needs", "satisfied with the range of topics", "some information was unclear"

- **Resources/Materials**: Broad remarks about learning materials and resources.
  - Keywords: material, resource, handout, pamphlets, guides, recordings
  - Examples: "really liked the handouts and documents", "I was very impressed with the resources", "the learning materials were excellent"

### Learning Process
Feedback about how learning happened — the methods, engagement, and knowledge exchange.
Context elements under this sub-group:
- **Collaborative Learning**: How knowledge was shared and how engaging the learning experience was.
  - Keywords: learning, knowledge, engaging, educational, insight, takeaways
  - Examples: "sharing and transferring knowledge with each other", "engaging way to exchange information on how others use this tool", "method for learning each other's use cases was great"

- **Knowledge Sharing**: General remarks about the knowledge exchange interaction process.
  - Keywords: Knowledge Exchange, sharing, learning, collaboration, information flow, exchange
  - Examples: "I liked the knowledge sharing during the session", "give more time for the knowledge exchange portion", "it was the knowledge exchange"

- **Learning Methods**: Relates to the learning methods used during the conference.
  - Keywords: methods, sessions, presentations, workshops, demos, demonstrations
  - Examples: "great learning methods throughout the conference", "I liked the mediums used to deliver content", "really enjoyed the variety of learning methods"

---

## 3. Conference Operations

Feedback about the organizational execution of the event — how the conference was planned, communicated, and managed. Evaluated from the lens of "did the organizers do their job well?"

### Planning & Coordination
Feedback about overall conference organization, scheduling, and the registration process.
Context elements under this sub-group:
- **Conference**: General feedback about the overall conference experience as an event.
  - Keywords: conference, event, management, operations, organization, coordination, administration
  - Examples: "the conference was okay", "I needed more of the event experience", "the conference was the worst ever"

- **Conference Registration**: Broad remarks about the conference registration process.
  - Keywords: registration, sign-up, enrollment, process, check-in, ticketing, booking
  - Examples: "the conference registration was okay", "the sign-ups needed more improvement", "registration was the worst"

- **Conference Scheduling**: General comments about conference scheduling.
  - Keywords: schedule, timing, agenda, sessions, calendar, planning, program
  - Examples: "scheduling was acceptable", "the agenda was nice", "agenda of the conference was the worst I have ever seen"

### Communication
Feedback about how information was communicated to attendees before and during the event.
Context elements under this sub-group:
- **Messaging & Awareness**: General comments about messaging and awareness efforts.
  - Keywords: messaging, communication, awareness, information, notifications, updates, announcements
  - Examples: "the announcements were okay", "the updates were the worst", "the communication was nice"

### Exhibition Space
Feedback about the TechZone or expo area organized by the conference.
Context elements under this sub-group:
- **TechZone**: Attendee experiences within the TechZone area of the conference.
  - Keywords: TechZone, demo area, product demos, interactive space, learning area
  - Examples: "I learned a lot exploring the demos in the TechZone", "the TechZone added a lot to my conference experience", "I enjoyed spending time in the TechZone talking to your team"

---

## 4. Technology & Tools

Feedback about the technical infrastructure used at the conference — digital platforms, physical equipment, and network connectivity — evaluated for functionality and reliability.

### Digital Tools
Feedback about software or app-based tools used during the event.
Context elements under this sub-group:
- **Application/Software**: General comments related to a specified or named application or software used during an event.
  - Keywords: software, application, platform, app, system, tool, "name of application", "name of software"
  - Examples: "the app is okay", "the conference software is best", "conference application is a plus"

### Physical Technology
Feedback about physical equipment and hardware used to support sessions and connectivity.
Context elements under this sub-group:
- **Technological Tools**: Refers to physical technological tools provided during the conference.
  - Keywords: tool, technology, equipment, physical, computer, laptop, clicker, laser pointer, projector, mouse, keyboard, headset
  - Examples: "the tools were the best", "the equipment is good", "projector was useful"

- **Wi-Fi**: Broad comments related to Wi-Fi service.
  - Keywords: Wi-Fi, wireless, internet, connection, network, access, service
  - Examples: "the Wi-Fi was nice", "wireless connection was good", "I didn't like the wireless network"

---

## 5. Community & Social

Feedback about the relational and social fabric of the conference — the sense of belonging, peer connections, and networking opportunities.

### Community Atmosphere
Feedback about the overall community feel, social dynamics, and sense of belonging.
Context elements under this sub-group:
- **Community**: General comments related to community interactions and experiences.
  - Keywords: community, group, belonging, social connection, interaction, togetherness, network
  - Examples: "the conference community felt inclusive and welcoming", "I enjoyed being part of the BLUENOTES community", "the community contributed positively to the event atmosphere"

- **Community Social Interactions**: Relates to social dynamics and interactions within the conference community.
  - Keywords: community, networking, social, interaction, connections
  - Examples: "the community felt welcoming", "I enjoyed networking with others", "social events helped connect people"

### Networking Opportunities
Feedback specifically about structured networking activities and the quality of professional connections made.
Context elements under this sub-group:
- **Networking**: General comments about networking activities and opportunities.
  - Keywords: networking, connections, meeting people, contacts, interaction, socializing, relationships
  - Examples: "I really enjoyed the networking opportunities", "meeting other attendees was a highlight", "the social interactions during breaks were engaging"

---

## 6. People

Feedback about specific individuals or groups present at the conference — evaluated on performance, demeanor, expertise, and availability. Distinct from Community & Social, which is about the group experience rather than individual evaluation.

### Session Leaders
Feedback about the people who led, presented, or advised in sessions.
Context elements under this sub-group:
- **Speakers/Presenters**: Broad feedback on speakers or presenters.
  - Keywords: speaker, presenter, lecturer, panelist, talk, session, presentation
  - Examples: "I liked the contributions from the presenters", "overall the speakers added to the conference experience"

- **Experts/Consultants**: Broad remarks about experts or consultants.
  - Keywords: expert, consultant, advisor, specialist
  - Examples: "some consultants participated in discussions", "experts and consultants were part of the conference lineup"

### Conference Support
Feedback about the people responsible for running and supporting the event.
Context elements under this sub-group:
- **Staff**: General comments about conference or company staff.
  - Keywords: staff, team, volunteer
  - Examples: "the staff were friendly and welcoming throughout the event", "volunteers were always around to help", "the conference team made everything run smoothly"

### Attendees & Others
Feedback about fellow attendees or unidentified individuals at the event.
Context elements under this sub-group:
- **Participants/Attendees**: General comments pertaining to participants or attendees.
  - Keywords: attendee, participant, audience, crowd, engagement, presence, behavior
  - Examples: "the audience seemed really engaged in the keynote", "participants interacting well during breakout groups", "attendees were actively participating in discussions"

- **Unspecified Person**: General feedback on an unidentified or unspecified individual involved in the event.
  - Keywords: person, individual, someone, he, she, personal name, them, they, her, him
  - Examples: "Kate was the best", "she was not good", "he was the worst"

---

## 7. Venue & Hospitality

Feedback about the physical environment, comfort, and tangible hospitality experience — the spaces, accommodations, food, and city hosting the conference.

### Event Venue
Feedback about the physical conference spaces.
Context elements under this sub-group:
- **Conference Venue**: The physical environment in which the conference takes place.
  - Keywords: venue, conference venue, facility, conference center, building, meeting room, washroom, restroom
  - Examples: "I liked the conference venue this year", "the building was very nice", "the conference rooms are just perfect"

### Accommodations
Feedback about hotel lodging and overnight experience.
Context elements under this sub-group:
- **Hotel**: Broad feedback on hotel accommodations related to the event.
  - Keywords: hotel, accommodation, lodging, stay, rooms, reservation, property
  - Examples: "the hotel was nice", "I enjoyed staying at the hotel", "the lodging arrangements were good"

### Food & Beverages
Feedback about meals, catering, and refreshments during the conference.
Context elements under this sub-group:
- **Food/Beverages**: General comments on food and beverage services.
  - Keywords: food, beverage, catering, meals, drinks, refreshments, snacks
  - Examples: "I appreciated the catering services during workshop sessions", "the conference provided adequate snacks during breaks", "food service staff were attentive during meal breaks"

### Location
Feedback about the city or geographic setting of the conference.
Context elements under this sub-group:
- **Location (City)**: Attendee sentiment about the city where the conference is held.
  - Keywords: city, downtown, urban, vibe, atmosphere, lively, clean, safe, walkable, culture, architecture, history, nightlife, things to do
  - Examples: "the city was vibrant and full of things to do", "I loved the architecture and historical feel of the city", "the city felt clean, safe, and easy to get around"

---

## 8. Personal Impact

Feedback about individual-level outcomes — how the conference changed or affected the attendee. These are results, not activities: distinct from Learning & Content (what was taught) and Community (who was met).

### Emotional Response
Feedback about feelings and emotional reactions triggered by the conference experience.
Context elements under this sub-group:
- **Emotional Impact**: Relates to the emotional response attendees had as a result of an experience.
  - Keywords: inspired, energized, moved, uplifted, motivated, drained, overwhelmed
  - Examples: "I was so moved by the keynote presentation", "I left feeling emotionally drained", "never have I ever felt so energized after a workshop"

### Cognitive & Perspective Change
Feedback about shifts in thinking, mindset, or how attendees approach their work.
Context elements under this sub-group:
- **Mindset Shift**: Relates to changes in how attendees think, view problems, or approach their work.
  - Keywords: changed how I think, new perspective, reframed, rethinking, shifted my mindset, realized
  - Examples: "the workshop changed how I think about our team dynamics", "the opportunity to reframe my approach to problem-solving", "I will now be more mindful about safeguarding members' information"

### General Personal Outcomes
Broad feedback about personal impact and takeaways that doesn't resolve to a specific emotion or mindset shift.
Context elements under this sub-group:
- **Personal Impact & Outcomes**: Captures the effects an experience had on attendees' thinking, emotions, and takeaways, independent of product evaluation.
  - Keywords: impact, outcome, learned a lot, changed my mind, feel, confident in my ability, gained knowledge, gained understanding
  - Examples: "the conference has impacted me in fantastic ways", "I've learned so much and have many takeaways", "I left feeling disillusioned about the state of AI in the workplace"

---

## Parked — No Placement Yet

The following topics have ambiguous or unclear placement and are held aside until we have a clearer view:

| Topic | Why Ambiguous |
|---|---|
| Social Events | Has venue-like physical attributes but is clearly a social/community activity — straddles Venue & Hospitality and Community & Social |
| Gained Knowledge/Expertise | A learning *outcome* — unclear if it belongs in Learning & Content or Personal Impact |
| Technology | Generic umbrella label for "technology at the event" — may just fold into Technology & Tools |
| People | Generic umbrella label for "individuals at the conference" — may just fold into People cluster |
| Event Experience | Broad catch-all label — unclear if it survives or gets retired |
| Event Experience & Technology | Broad catch-all label — likely a legacy hierarchy node, may get retired |
