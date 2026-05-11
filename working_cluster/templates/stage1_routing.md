# Stage 1: Cluster Routing Template

**Version:** 1.0  
**Purpose:** Generate category-level routing prompt from cluster metadata  
**Input:** Cluster metadata files (all 5 clusters)  
**Output:** Cluster routing prompt for LLM classification

---

## Template Structure

```
[INTRODUCTION]

[COMMENT TO ANALYZE]

---

[CLUSTERS]

---

[KEY PATTERNS]

---

[CRITICAL DISTINCTIONS]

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
You are an expert conference feedback analyzer. Extract all cluster-level feedback from this comment.
```

*Static—no substitution needed.*

### COMMENT TO ANALYZE

```
COMMENT TO ANALYZE:
{{COMMENT}}
```

**Variable:** `{{COMMENT}}` — The user's input comment to classify

### CLUSTERS Section

```
CLUSTERS:

{{#each CLUSTERS}}
**{{name}}**
{{definition}}

{{#if subcategories}}
Sub-aspects:
{{#each subcategories}}
- {{.}}
{{/each}}

{{/if}}
{{/if}}
```

**Variables:**
- `{{CLUSTERS}}` — Array of all cluster objects
- `{{name}}` — Cluster name (e.g., "Products & Services")
- `{{definition}}` — Cluster semantic definition
- `{{subcategories}}` — Optional list of sub-aspects

**Example output:**
```
**Products & Services**
Feedback about company's products/services — NOT conference experience.

Sub-aspects:
- Product Features & Functionality
- Product Quality & Performance
- Customer Support & Services
- Business Outcomes
- Business Relationship
```

### KEY PATTERNS Section

```
KEY PATTERNS:

{{#each CLUSTERS}}
{{name|uppercase}}: {{keywords_string}}
{{/each}}
```

**Variables:**
- `{{keywords_string}}` — Comma-separated keywords from cluster's key_* field
- `{{name|uppercase}}` — Cluster name in uppercase for heading

**Example output:**
```
KEY PATTERNS:

PRODUCTS & SERVICES: great, love, excellent, pricing, features, support, Blue, MTM
TECHNOLOGY & TOOLS: WiFi, app, connection, slow, equipment, projector, microphone
CONFERENCE OPERATIONS: registration, schedule, messaging, announcement, TechZone
VENUE & HOSPITALITY: venue, hotel, room, comfortable, city, food, catering
PEOPLE: speaker, presenter, staff, expert, consultant, attendee, participant
```

### CRITICAL DISTINCTIONS Section

```
CRITICAL DISTINCTIONS:

This section captures known ambiguities and how to resolve them.

{{#each AMBIGUITIES}}
**{{id}}) {{name}}**
{{description}}
→ {{resolution}}

{{/each}}
```

**Variables:**
- `{{AMBIGUITIES}}` — Array of ambiguity objects from ALL clusters
- `{{id}}`—Ambiguity ID
- `{{name}}` — Ambiguity name
- `{{description}}` — What makes this ambiguous
- `{{resolution}}` — How to disambiguate

**Example output:**
```
CRITICAL DISTINCTIONS:

**1) Commercial products vs Conference app**
Commercial products (Blue, MTM) belong in Products & Services.
Conference event apps belong in Technology & Tools.
→ Conference event app → Technology & Tools. Commercial products → Products & Services.

**2) TechZone vs Technology**
TechZone is a managed exhibition space. Technology refers to technical infrastructure.
→ TechZone is about the space. Equipment goes to Technology & Tools.
```

### EXTRACTION RULES Section

```
EXTRACTION RULES:

1. Extract EXACT excerpts from the comment
2. Multiple spans allowed if multiple clusters discussed
3. One cluster per excerpt
4. Sentiment: positive/negative/neutral/mixed
   - Split different sentiments into separate spans
5. Combine same cluster feedback if same sentiment
6. Skip vague fragments with no clear subject
```

*Static—no substitution needed. Based on reference implementation.*

### EXAMPLES Section

```
EXAMPLES:

{{#each EXAMPLES}}
Comment: "{{comment}}"
{{"classifications": [{{"excerpt": "{{excerpt}}", "reasoning": "{{reasoning}}", "cluster": "{{cluster}}", "sentiment": "{{sentiment}}"}}]}}

{{/each}}
```

**Variables:**
- `{{EXAMPLES}}` — Array of example objects from all clusters
- `{{comment}}` — Full example comment
- `{{excerpt}}` — Extracted span
- `{{reasoning}}` — Why this cluster
- `{{cluster}}` — Cluster name
- `{{sentiment}}` — positive/negative/neutral/mixed

**Generate examples by:**
1. Taking 2-3 best examples from each cluster's topic examples
2. Converting them to cluster-level examples
3. Focusing on clear classification cases

### JSON SCHEMA Section

```
OUTPUT SCHEMA:

Return ONLY valid JSON matching this schema:

{
  "classifications": [
    {
      "excerpt": "string (exact text from comment)",
      "reasoning": "string (why this cluster)",
      "cluster": "string (cluster name)",
      "sentiment": "string (positive|negative|neutral|mixed)"
    }
  ]
}

Return empty classifications if no clear cluster-level feedback.
```

*Static—no substitution needed.*

---

## Variable Reference

| Variable | Type | Source | Example |
|----------|------|--------|---------|
| `{{COMMENT}}` | string | User input | "The WiFi was slow..." |
| `{{CLUSTERS}}` | array | Cluster metadata files | 5 cluster objects |
| `{{AMBIGUITIES}}` | array | All cluster metadata | 5 ambiguity objects |
| `{{EXAMPLES}}` | array | Topic metadata examples | ~5-10 examples |
| `{{name}}` | string | Cluster object | "Products & Services" |
| `{{definition}}` | string | Cluster object | "Feedback about company's..." |
| `{{subcategories}}` | array | Cluster object | ["Feature & Functionality", ...] |
| `{{keywords_string}}` | string | Cluster.key_* fields | "great, love, excellent, ..." |

---

## Templating Strategy

### Approach 1: Jinja2 (Recommended)

Use Jinja2 templating with filters:

```jinja2
KEY PATTERNS:
{% for cluster in CLUSTERS %}
{{ cluster.name|upper }}: {{ cluster.key_products|join(', ') if cluster.key_products }}
{% endfor %}
```

### Approach 2: String Substitution

Simple string replace (less powerful):

```python
template = template.replace("{{CLUSTERS}}", clusters_section)
template = template.replace("{{AMBIGUITIES}}", ambiguities_section)
```

### Approach 3: f-string Preprocessing

Convert template to Python and use f-strings:

```python
def generate_stage1(comment, clusters_list):
    return f"""..."""  # With sections built in code
```

---

## Generation Algorithm

```
1. Load all 5 cluster metadata files
2. Extract cluster definitions and sub-aspects
3. Build CLUSTERS section (loop through clusters)
4. Build KEY PATTERNS section (aggregate keywords)
5. Build CRITICAL DISTINCTIONS section (all ambiguities)
6. Extract 2-3 examples per cluster from topic metadata
7. Build EXAMPLES section
8. Combine all sections with INTRODUCTION + RULES + SCHEMA
9. Return complete prompt string
```

---

## Example Generated Prompt (Partial)

```
You are an expert conference feedback analyzer. Extract all cluster-level feedback from this comment.

COMMENT TO ANALYZE:
The WiFi was slow, but the staff were very helpful. The venue was spacious.

---

CLUSTERS:

**Products & Services**
Feedback about company's products/services — NOT conference experience.

**Technology & Tools**
Technical infrastructure at conference — functionality and reliability.

**Conference Operations**
Organizational execution — planning, management, communications.

**Venue & Hospitality**
Physical environment, comfort, facilities, accommodations, hospitality services.

**People**
Evaluation of individuals — performance, traits, roles.

---

KEY PATTERNS:

PRODUCTS & SERVICES: great, love, excellent, pricing, features, support
TECHNOLOGY & TOOLS: WiFi, app, connection, slow, equipment, projector
CONFERENCE OPERATIONS: registration, schedule, messaging, announcement, TechZone
VENUE & HOSPITALITY: venue, hotel, room, comfortable, city, food
PEOPLE: speaker, staff, expert, consultant, attendee

---

CRITICAL DISTINCTIONS:

**1) Commercial products vs Conference app**
→ Conference event app → Technology & Tools. Commercial products → Products & Services.

[... more rules ...]

---

EXTRACTION RULES:

1. Extract EXACT excerpts from the comment
2. Multiple spans allowed if multiple clusters discussed
3. One cluster per excerpt

[... etc ...]
```

---

## Notes & Considerations

### Scalability
- This template scales to N clusters (though our system uses 5)
- Adding new clusters requires only adding to metadata files, not modifying template

### Extensibility
- Optional fields (subcategories, key_* fields) are conditionally included
- Template can be simplified by removing optional sections if needed

### Validation
- Generated prompts should be checked for:
  - All clusters are listed
  - All keywords are present
  - All ambiguities are explained
  - Examples match current metadata

### Performance
- Generation is fast (O(n) where n = number of clusters)
- Suitable for runtime generation or pre-generation at startup

