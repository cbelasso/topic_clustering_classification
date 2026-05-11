# Conference Taxonomy — Boundary Cases

Topics in the conference flat taxonomy whose placement is *non-obvious* — where
multiple clusters could plausibly absorb them and a curator has to make a
judgment call. Use this as:

- **Regression test** for clustering pipeline runs (does the new run get these right?)
- **Source material** for prompt-level guidance ("common mistakes to avoid")
- **Reviewer onboarding** — quick read on what the hard calls are and why

Each entry: the topic, why it's a boundary case, the **intended** placement, and
the wrong-but-tempting alternatives with one-line rationale.

---

## Umbrella / catch-all topics — PARK

These topic names are generic catch-alls that exist *alongside* specific topics
covering the same ground. They are labels in the source taxonomy, not semantic
peers of the specific topics. Absorbing them into a cluster forces a multi-axis
boundary; parking them keeps clusters clean.

| Topic | Intended placement | Why parked, not absorbed |
|---|---|---|
| `Event Experience` | **Park** | Generic experience label; specific clusters (Operations, Tech, Personal Impact, Community) cover the actual evaluative dimensions. Absorbing it forces a "general experience" cluster with a vague boundary. |
| `Event Experience & Technology` | **Park** | Same as above + already names two distinct axes in the topic itself. |
| `Conference` | **Park** | Generic event label; covered piecewise by Operations, Venue, Personal Impact. |
| `Technology` | **Park** | Generic infrastructure label; specific tech topics (Application/Software, Technological Tools, Wi-Fi) cover the actual evaluative dimensions. |
| `People` | **Park** | Generic individual label; specific role topics (Speakers, Staff, Experts, Participants, Unspecified Person) cover the actual evaluative dimensions. |

**Tell-tale sign these should be parked**: the topic name is a single noun that
matches the cluster name itself (e.g. a `Technology` topic would sit in a
"Technology" cluster). That's an umbrella label, not a topic.

---

## Topics with genuine cluster-boundary tension

### `Speakers/Presenters` → **People**, NOT Community & Social

Speakers are *individuals* evaluated on professional traits (expertise,
clarity, demeanor). Community is *group dynamics* evaluated on inclusiveness
and belonging. The fact that speakers interact with attendees doesn't make
this a Community topic — the evaluation axis is what matters.

### `Staff` → **People**, NOT Conference Operations

Staff are evaluated as individuals (helpfulness, friendliness, availability).
Operations is about processes (registration, scheduling, communications). Same
distinction as above: the axis is "evaluation of individuals on traits", not
"the operation they support".

### `Experts/Consultants` → **People**, NOT Conference Operations / Products

Same logic. They are individuals being evaluated. The fact that they sometimes
do product-adjacent work or operate during the event doesn't move them.

### `Application/Software` → **Technology & Tools**, NOT Products & Services

This is the conference app, not a commercial product. The disambiguation rule
to write into the cluster prompt: "the conference event app belongs here;
commercial products like Blue/MTM belong in Products & Services".

### `TechZone` → **Conference Operations**, NOT Technology & Tools

TechZone is an exhibition space *organized by the conference*. It's an
operations topic (a managed conference area), not a tech-infrastructure topic.
The model trips on the "Tech" prefix in the topic name.

### `Social Events` → **Community & Social**

Has venue-shaped attributes (cost, cleanliness, safety) AND community-shaped
attributes (peer interaction, belonging). The dominant semantic axis is
*social engagement*, not venue logistics. v3 hand-curated parks this; we place
in Community as the stronger peer group given that "Social" is in the topic
name and the evaluation lens is interaction-quality.

### `Gained Knowledge/Expertise` → **Personal Impact**, NOT Learning & Content

A learning *outcome* (what the attendee took away), not a learning *activity*.
The cluster boundary is "what changed in me" vs "what was taught". v3 parks
this; 235B places in Personal Impact, which is defensible.

### `Emotional Impact`, `Mindset Shift`, `Personal Impact & Outcomes` → **Personal Impact**

Internal outcomes (how the attendee was changed). Easy to confuse with
Community (interaction-driven), but a feeling or mindset shift is *not* an
interaction. The axis is post-event personal effect.

### `Messaging & Awareness` → **Conference Operations**, NOT Learning & Content

Attendee-facing communications about the event (announcements, updates) are
operational, not educational content. The model gets distracted by the word
"Awareness" which sounds learning-adjacent.

---

## Quick regression checklist

For any new clustering run on the conference config, confirm:

- [ ] All 5 umbrella topics (`Event Experience`, `Event Experience & Technology`, `Conference`, `Technology`, `People`) are parked.
- [ ] `Speakers/Presenters`, `Staff`, `Experts/Consultants` all in the People cluster.
- [ ] `Application/Software` in Technology, NOT Products.
- [ ] `TechZone` in Operations, NOT Technology.
- [ ] `Social Events` in Community.
- [ ] `Gained Knowledge/Expertise` in Personal Impact.
- [ ] `Messaging & Awareness` in Operations.

Failures here usually indicate either (a) bundle-regression in stage 1 (wrong
axis bundling), or (b) the model treating umbrella labels as semantic peers.
