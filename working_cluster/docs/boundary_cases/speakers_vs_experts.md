# Boundary Case: Speakers/Presenters vs Experts/Consultants

**Severity:** LOW | **Frequency:** Occasional | **Rule:** Primary evaluation context

---

## The Ambiguity

Both topics evaluate *individuals* on *professional traits*. The ambiguity: someone can be both a speaker (gave a presentation) and an expert (provided advice).

**Question:** When both roles are present, which classification applies?

---

## The Rule

**Classify based on PRIMARY EVALUATION CONTEXT.**

Ask: "What role is the comment evaluating them in?"

### Decision Tree

```
Does the comment evaluate PRESENTATION QUALITY?
├─ YES (clarity, engagement, delivery, session content)
│   └─ → SPEAKERS/PRESENTERS
│
Does the comment evaluate EXPERTISE/KNOWLEDGE/GUIDANCE?
├─ YES (knowledge level, helpfulness, problem-solving, responsiveness)
│   └─ → EXPERTS/CONSULTANTS
│
Are both equally present?
└─ → Use PRIMARY EMPHASIS
    - If presentation quality is main point: SPEAKERS/PRESENTERS
    - If expertise is main point: EXPERTS/CONSULTANTS
    - If truly ambiguous: Default to EXPERTS/CONSULTANTS
```

---

## Examples

### Clear Speakers/Presenters

| Comment | Why |
|---|---|
| "The keynote was engaging and informative" | Evaluates presentation quality |
| "The presenter explained complex concepts clearly" | Presentation delivery (clarity) |
| "I disliked the presentation style" | Presentation quality (style) |
| "Great balance between strategy and operations in the session" | Session content delivery |

### Clear Experts/Consultants

| Comment | Why |
|---|---|
| "The consultant was extremely knowledgeable" | Expertise level |
| "The expert provided excellent guidance on implementation" | Advisory/helpfulness |
| "They answered all our technical questions thoroughly" | Knowledge/responsiveness |
| "The specialist was very responsive to our needs" | Responsiveness/expertise |

### Ambiguous (Both Roles)

| Comment | Primary Emphasis | Classification |
|---|---|---|
| "The consultant gave a great presentation and was very knowledgeable" | Knowledge/expertise → | **Experts/Consultants** |
| "The expert presented clearly and had deep knowledge of the subject" | Expertise (both valued) → | **Experts/Consultants** |
| "The presenter was knowledgeable but delivery was poor" | Presentation quality (criticism) → | **Speakers/Presenters** |
| "Both an excellent speaker and incredibly knowledgeable expert" | Equal emphasis → | **Experts/Consultants** (default) |

---

## Distinction Summary

| Dimension | Speakers/Presenters | Experts/Consultants |
|---|---|---|
| **Role Being Evaluated** | Session leader | Advisor/expert |
| **Key Traits** | Clarity, engagement, presentation skills, delivery | Knowledge, expertise, helpfulness, responsiveness |
| **Context** | "Gave a presentation" | "Provided expert guidance" |
| **Role Duration** | Event-specific (during the session) | Ongoing or situational (advisory) |
| **Example Praise** | "Clear and engaging presentation" | "Knowledgeable and helpful" |
| **Example Criticism** | "Hard to follow" | "Didn't know the answer" |

---

## Test Cases

### Test 1: Workshop Leader
**Comment:** "The workshop facilitator was excellent—very clear explanations and great interactive activities."
- **Why:** Evaluates presentation/facilitation quality
- **Answer:** **Speakers/Presenters**

### Test 2: Technical Advisor
**Comment:** "Our Customer Success Manager provided invaluable guidance on implementation strategies."
- **Why:** Evaluates advisory/expertise quality
- **Answer:** **Experts/Consultants**

### Test 3: Expert Presenter
**Comment:** "The session on AI was fantastic—the speaker clearly knew the subject matter inside and out."
- **Why:** Both roles (presenter + expert), but primary: presentation quality
- **Answer:** **Speakers/Presenters**

### Test 4: Consulting Expert
**Comment:** "The consultant who presented was incredibly knowledgeable and helped us solve our biggest technical challenge."
- **Why:** Both roles, but primary: expertise/problem-solving
- **Answer:** **Experts/Consultants**

---

## Regression Checklist

- [ ] Comments about presentation **delivery/clarity** → Speakers/Presenters
- [ ] Comments about **expertise level** → Experts/Consultants
- [ ] Comments about **session engagement** → Speakers/Presenters
- [ ] Comments about **problem-solving help** → Experts/Consultants
- [ ] Comments praising both equally → Default to Experts/Consultants

