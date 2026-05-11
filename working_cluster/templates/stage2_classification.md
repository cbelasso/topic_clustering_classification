# Stage 2: Per-Cluster Topic Classification Template

**Version:** 1.0  
**Purpose:** Generate topic classification prompt from cluster metadata  
**Input:** Single cluster metadata file  
**Output:** Topic extraction prompt for cluster-specific classification

---

## Template Structure

```
[INTRODUCTION]

[COMMENT TO ANALYZE]

---

[ELEMENTS TO IDENTIFY]

---

[CRITICAL DISAMBIGUATION RULES]

---

[EXTRACTION RULES]

---

[EXAMPLES]

---

[JSON SCHEMA]
```

---

## Template Variables & Substitutions

### INTRODUCTION

```
You are an expert conference feedback analyzer. Extract {{CLUSTER_NAME}} feedback from this comment.

This prompt is designed for comments already routed to "{{CLUSTER_NAME}}" by the Stage 1 routing prompt.
```

**Variables:**
- `{{CLUSTER_NAME}}` — Cluster name (e.g., "Products & Services")

### COMMENT TO ANALYZE

```
COMMENT TO ANALYZE:
{{COMMENT}}
```

**Variable:** `{{COMMENT}}` — User's input comment

### ELEMENTS TO IDENTIFY Section

```
ELEMENTS TO IDENTIFY:

{{#each TOPICS}}
**{{name}}**
{{definition}}

{{#if sub_elements}}
Sub-aspects:
{{#each sub_elements}}
- {{.}}
{{/each}}

{{/if}}
INCLUDES: {{includes|join(', ')}}
EXCLUDES: {{excludes|join(', ')}}

{{/each}}
```

**Variables:**
- `{{TOPICS}}` — Array of all topics in cluster
- `{{name}}` — Topic name
- `{{definition}}` — Topic semantic definition
- `{{sub_elements}}` — Optional sub-aspects
- `{{includes}}` — Inclusion guidance (array)
- `{{excludes}}` — Exclusion guidance (array)

**Example output (Products cluster):**
```
ELEMENTS TO IDENTIFY:

**Praise of Products and/or Services**
Positive feedback about functionality, quality, pricing, support.

Sub-aspects:
- Product Features & Capabilities
- Product Performance & Reliability
- Customer Service Quality
- Business Value

INCLUDES: Praise of products/services, positive features, support quality, pricing satisfaction
EXCLUDES: General praise without product focus, staff evaluation (not service), conference experience

**Complaints of Products and/or Services**
Negative feedback about performance, features, pricing, support.

INCLUDES: Complaints about functionality, bugs, slow performance, poor support
EXCLUDES: Intent to leave (separate topic), general dissatisfaction, venue complaints
```

### CRITICAL DISAMBIGUATION RULES Section

```
CRITICAL DISAMBIGUATION RULES:

{{#each CRITICAL_RULES}}
**{{rule_id}}) {{title}}**
{{description}}

{{#if example_positive}}
Correct: {{example_positive}}
{{/if}}
{{#if example_negative}}
Incorrect: {{example_negative}}
{{/if}}

{{/each}}
```

**Variables:**
- `{{CRITICAL_RULES}}` — Array of all critical rules from all topics
- `{{rule_id}}` — Rule ID
- `{{title}}` — Rule title
- `{{description}}` — Detailed explanation
- `{{example_positive}}` — Correct classification example
- `{{example_negative}}` — Incorrect classification example

**Example output:**
```
CRITICAL DISAMBIGUATION RULES:

**1) Praise (Positive Sentiment) vs Complaints (Negative Sentiment)**
Some comments mention both positive and negative aspects. Split into separate spans based on sentiment.

Correct: "The product is great" → 1 span, Praise
Incorrect: "Good features but slow" → 2 spans (features=praise, slow=complaints)

**2) Product Features vs Product Performance**
Features = what the product can do. Performance = how well it works.

Correct: "Analytics features are powerful" → Features
Incorrect: "Analytics runs slowly" → Performance

**3) Intent to Buy vs Complaints**
Complaints focus on current issues. Intent to buy expresses future interest.

Correct: "Bug in the system" → Complaints
Incorrect: "We might adopt this" → Intent to Buy
```

### EXTRACTION RULES Section

```
EXTRACTION RULES:

1. Extract EXACT excerpts from the comment
2. A comment can have MULTIPLE topics
3. Split different topics into separate spans
4. Combine same topic feedback if same sentiment
5. Sentiment: positive/negative/neutral/mixed
   - Split same topic if different sentiment
6. Return empty classifications if no clear {{CLUSTER_NAME}} feedback

KEYWORD INDICATORS:

{{#each TOPICS}}
**{{name}}:** {{keywords|join(', ')}}
{{/each}}
```

**Variables:**
- `{{CLUSTER_NAME}}` — Cluster name
- `{{TOPICS}}` — Array of topics
- `{{keywords}}` — Keywords for each topic

**Example output:**
```
KEYWORD INDICATORS:

**Praise:** great, love, excellent, impressive, intuitive, valuable, outstanding
**Complaints:** poor, bad, frustrating, issue, problem, bug, unreliable
**Intent to Buy:** buy, purchase, adopt, interested, considering, recommend
**Intent to Leave:** cancel, discontinue, switch, leave, stop using, not renew
```

### EXAMPLES Section

```
EXAMPLES:

{{#each EXAMPLES}}
Comment: "{{comment}}"
{{"classifications": [{{"excerpt": "{{excerpt}}", "reasoning": "{{reasoning}}", "topic": "{{topic}}", "sentiment": "{{sentiment}}"}}]}}

{{/each}}

---

NEGATIVE EXAMPLES (Comments with NO {{CLUSTER_NAME}} feedback - return empty):

{{#each COUNTER_EXAMPLES}}
Comment: "{{comment}}"
{{"classifications": []}}
Reasoning: {{reason}}

{{/each}}
```

**Variables:**
- `{{EXAMPLES}}` — Array of positive examples from topics
- `{{COUNTER_EXAMPLES}}` — Array of counter-examples from topics
- `{{comment}}` — Example comment
- `{{excerpt}}` — Extracted span
- `{{reasoning}}` — Why this classification
- `{{topic}}` — Topic name
- `{{sentiment}}` — Sentiment value
- `{{reason}}` — Why this is NOT {{CLUSTER_NAME}}

**Example output:**
```
EXAMPLES:

Comment: "The product's intuitive features are truly impressive."
{{"classifications": [{{"excerpt": "The product's intuitive features are truly impressive", "reasoning": "Positive feedback on product features", "topic": "Praise of Products and/or Services", "sentiment": "positive"}}]}}

Comment: "We need faster performance and better support responsiveness."
{{"classifications": [{{"excerpt": "We need faster performance", "reasoning": "Product performance issue", "topic": "Complaints of Products and/or Services", "sentiment": "negative"}}, {{"excerpt": "better support responsiveness", "reasoning": "Customer support quality issue", "topic": "Complaints of Products and/or Services", "sentiment": "negative"}}]}}

---

NEGATIVE EXAMPLES (no Products & Services feedback):

Comment: "The venue was beautiful and the WiFi worked great."
{{"classifications": []}}
Reasoning: Venue and WiFi are Technology & Tools / Venue & Hospitality, not Products & Services.

Comment: "The speakers were knowledgeable and engaging."
{{"classifications": []}}
Reasoning: Speaker quality is People cluster, not Products & Services.
```

### JSON SCHEMA Section

```
OUTPUT SCHEMA:

Return ONLY valid JSON matching this schema:

{
  "classifications": [
    {
      "excerpt": "string (exact text from comment)",
      "reasoning": "string (why this topic)",
      "topic": "string (topic name from this cluster)",
      "sentiment": "string (positive|negative|neutral|mixed)"
    }
  ]
}

Rules:
- Return empty classifications [] if no {{CLUSTER_NAME}} feedback
- Each excerpt must be one topic only
- Sentiment must be one of: positive, negative, neutral, mixed
```

*Static—generated from cluster template.*

---

## Variable Reference

| Variable | Type | Source | Example |
|----------|------|--------|---------|
| `{{CLUSTER_NAME}}` | string | Cluster metadata | "Products & Services" |
| `{{COMMENT}}` | string | User input | "The app was slow..." |
| `{{TOPICS}}` | array | Cluster metadata | Topic objects |
| `{{CRITICAL_RULES}}` | array | All topic rules | Rule objects |
| `{{EXAMPLES}}` | array | Topic examples | Example objects |
| `{{COUNTER_EXAMPLES}}` | array | Topic counter-examples | Counter-example objects |
| `{{name}}` | string | Topic object | "Praise of Products..." |
| `{{definition}}` | string | Topic object | "Positive feedback..." |
| `{{keywords}}` | array | Topic object | ["great", "love", ...] |

---

## Generation Algorithm

```
For each cluster (5 iterations):
  1. Load cluster metadata file
  2. Extract cluster name and definition
  3. Build ELEMENTS section (loop through topics)
  4. Build CRITICAL DISAMBIGUATION RULES section (all topic rules)
  5. Build EXTRACTION RULES + KEYWORD INDICATORS
  6. Extract 3-4 best examples per cluster from topic metadata
  7. Extract 2-3 counter-examples per cluster
  8. Build EXAMPLES section
  9. Build JSON SCHEMA for this cluster
  10. Combine all sections into prompt
  11. Output to prompts/{{cluster_name}}.py
```

---

## Example Generated Prompt (Partial)

```
You are an expert conference feedback analyzer. Extract Products & Services feedback from this comment.

This prompt is designed for comments already routed to "Products & Services" by the Stage 1 routing prompt.

COMMENT TO ANALYZE:
Blue's analytics features are powerful, but the system is sometimes slow to respond.

---

ELEMENTS TO IDENTIFY:

**Praise of Products and/or Services**
Positive feedback about functionality, quality, pricing, support.

INCLUDES: Product features, good performance, support quality, pricing satisfaction
EXCLUDES: General praise, staff evaluation, conference experience

**Complaints of Products and/or Services**
Negative feedback about performance, features, pricing, support.

INCLUDES: Performance issues, bugs, poor support, pricing complaints
EXCLUDES: Intent to leave, general dissatisfaction, venue complaints

[... more topics ...]

---

CRITICAL DISAMBIGUATION RULES:

**1) Product Features vs Product Performance**
Features = what the product can do. Performance = how well it works.

Correct: "Analytics features are powerful" → Features
Incorrect: "Analytics is slow" → Performance

[... more rules ...]

---

OUTPUT SCHEMA:

{
  "classifications": [
    {
      "excerpt": "string",
      "reasoning": "string",
      "topic": "string (topic name)",
      "sentiment": "string (positive|negative|neutral|mixed)"
    }
  ]
}
```

---

## Output Files

After templating, each cluster generates one .py file in `prompts/`:

```
prompts/
├── products_and_services.py
├── technology_and_tools.py
├── conference_operations.py
├── venue_and_hospitality.py
└── people.py
```

Each file contains a function:

```python
def {{CLUSTER_NAME|snake_case}}_prompt(comment: str) -> str:
    """Extract {{CLUSTER_NAME}} feedback from comment."""
    return """{{GENERATED_PROMPT}}"""
```

---

## Notes & Considerations

### Template Flexibility
- Optional sections (sub_elements, key_* fields) are conditionally included
- If a topic has no examples, that topic is still included in ELEMENTS
- Counter-examples are optional and conditionally added

### Customization Points
- Add/remove sections as needed (e.g., remove sub_elements if not used)
- Adjust example count (currently 3-4 per cluster, can be 2-5)
- Modify keyword inclusion (currently uses all; can filter by frequency)

### Quality Checks
- Generated prompts should be validated to ensure:
  - All topics are listed
  - All includes/excludes are present
  - Examples match current metadata
  - Critical rules are complete
  - JSON schema is valid

### Performance
- Generation is fast per cluster (O(n) where n = topics per cluster)
- Can pre-generate all 5 prompts at startup (< 100ms)
- Or generate on-demand for flexibility

