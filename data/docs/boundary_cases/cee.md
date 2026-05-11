# CEE Taxonomy — Boundary Cases

Topics in `flat_cee_master_0424.yaml` whose placement is *non-obvious* — where
multiple clusters could plausibly absorb them and a curator has to make a
judgment call. The CEE domain has more entanglement than conference because HR
topics are conceptually linked (Onboarding is both a process AND an
experience moment).

Each entry: the topic, why it's a boundary case, the **intended** placement,
and the wrong-but-tempting alternatives with one-line rationale.

---

## Umbrella / catch-all topics — PARK or carefully placed

Same pattern as conference: generic topic names that exist alongside specific
variants. Absorbing them forces a multi-axis cluster.

| Topic | Intended placement | Why |
|---|---|---|
| `Behavioral Qualities` | **Park** | Could fit Management (leader behavior) or Culture (workplace norms). Refers to employee behaviors broadly, not limited to either. |
| `Communication` (the standalone) | **Park** | Generic version of `Communication (Managerial)` and `Organizational Communication`. The specific variants cover the actual cases; the generic risks duplicating. |
| `Technical Skills` (the standalone) | **Park** | Refers to employee technical abilities. Distinct from `Technical Skills (Managerial)`. No "Job Performance" cluster exists yet to absorb it. |
| `Organization` | **Park** (or accept in Strategy) | Broad organizational catch-all. Consistent with the other generics → park. Some curators may prefer to keep it in Organizational Strategy and Structure as a general bucket. |

**Failure mode to watch for**: a model may absorb these into a 16-topic dump
cluster (saw exactly this on 32B). Critique pass + the axis-form rules in
`stage1_prompt.py` are designed to prevent it.

---

## Topics with genuine cluster-boundary tension

### `Tuition/Learning Support Benefits` → **Compensation and Benefits**, NOT Learning & Career Growth

This is a financial benefit (the company pays for tuition), not a development
mechanism. Semantically it lives next to `Medical Insurance` and `Retirement`,
not next to `Mentoring/Coaching`. Disambig rule explicit: "tuition support is
a financial perk, not development content".

### `Wellness Program` → **Compensation and Benefits**, NOT Culture

Structured benefit (gym subsidies, mental health services), not a cultural
experience. Same logic as Tuition — the topic is about the *program* offered,
not the lived experience of wellbeing (which is a separate topic).

### `Recognition` → **Culture and Climate**, NOT Compensation

Non-financial appreciation (praise, awards). The financial side is `Bonus/
Incentives`. Recognition is about being *seen*, not being *paid*.

### `Mental Wellbeing`, `Physical Wellbeing`, `Work-Life Balance`, `Wellbeing (General)` → **Culture and Climate**, NOT Work Design

These are *experiences* of working, not the structural conditions that cause
them. Workload (how much) and Work Schedule (when) are operational; Mental
Wellbeing (how it feels) is cultural. Disambig rule: "mental wellbeing refers
to psychological state, not the operational causes like workload".

(Future revision could move these to a standalone Wellbeing cluster — flagged
as a potential improvement.)

### `Job Security` → **Work Design**, NOT Compensation / Culture

Employment stability is structural (organization-level decision about
continuity), not pay or felt experience. Defensible alternative: Culture (felt
sense of stability). Current placement biases toward the structural axis.

### `Career Advancement/Promotion` → **Learning, Development, and Career Growth**, NOT Compensation

Growth in role/responsibility, not salary increase. Disambig rule:
"advancement is role progression, not pay".

### `Onboarding`, `Offboarding`, `Recruitment/Candidate Experience`, `Recruitment/Staffing`, `Employee Turnover`, `Human Resource Management` → **HR Processes and Workforce Management**

These are *processes* in the employee lifecycle, not engagement / culture /
work design. Easy failure mode: bundling them into "Employee Experience" with
Engagement, Recognition, Trust, etc. (saw on 32B). Correct cluster needs an
explicit "HR Processes" axis.

### `Job Rotation/Transfer` → **Work Design**, NOT HR Processes

Internal mobility programs. Defensible either way — the axis call is whether
this is "structural design of work paths" (Work Design) or "HR-managed
mobility program" (HR Processes). Current placement leans Work Design;
flagging as a judgment call worth a curator review.

### `IT Department` → **HR Processes and Workforce Management**, NOT Technology Infrastructure

When framed as an *organizational unit* (alongside `HR Department`,
`Department (General)`), it's about org structure. When framed as the *team
providing tech support*, it's Technology. The disambig rule routes:
"organizational unit framing → HR; technical performance / support quality →
Tech". Defensible either way; flag for curator.

### `AI` → **Technology Infrastructure and Support**, NOT Career Growth / Learning

When discussed as workplace tools (automation, copilots), it's infrastructure.
When discussed as a *skill to learn*, it would be Career Growth — but the
input examples in the YAML frame it as deployed tools.

### `Mission/Vision/Values` → **Strategy and Structure**, NOT Culture

Formal guiding statements. Lived values in action belong in Culture. Disambig
rule: "tag here when referring to formal statements; use Culture for lived
experiences of values".

### `Organizational Communication` → **Strategy and Structure**, NOT Management

System-wide communication plans (org-level). Leader-to-team messaging is
`Communication (Managerial)` in Management cluster. The axis is *scope*: org
vs team.

### `Organization` (the umbrella topic) → **Strategy and Structure**

This is the only umbrella label not parked in the canonical CEE-235B output.
A consistent application of the parking rule would park it; current placement
keeps it as a general organizational bucket. Worth a curator decision.

---

## Quick regression checklist

For any new clustering run on the CEE config, confirm:

- [ ] `Behavioral Qualities`, `Communication` (standalone), `Technical Skills` (standalone) are parked.
- [ ] All HR lifecycle topics (`Onboarding`, `Offboarding`, `Recruitment/*`, `Employee Turnover`, `Human Resource Management`) live in HR Processes — NOT a generic "Employee Experience" dump.
- [ ] `Tuition/Learning Support Benefits` and `Wellness Program` in Compensation, NOT Career Growth or Culture.
- [ ] `Recognition` in Culture, NOT Compensation.
- [ ] `Career Advancement/Promotion` in Career Growth, NOT Compensation.
- [ ] `Mission/Vision/Values` in Strategy, NOT Culture.
- [ ] `Organizational Communication` in Strategy, NOT Management.
- [ ] `Mental Wellbeing` / `Physical Wellbeing` / `Work-Life Balance` in Culture (or, if you've split off a Wellbeing cluster, there).

Failures usually indicate either (a) the model bundling distinct semantic axes
into a dump cluster, (b) treating umbrella labels as semantic peers, or
(c) collapsing the formal/lived distinction (e.g. Mission/Values → Culture).
