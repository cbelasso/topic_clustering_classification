# Metadata Schema: Templated Prompt Generation

**Date:** 2026-05-11  
**Version:** 1.0  
**Status:** Formal Definition  

---

## Overview

This schema defines the structure for cluster and topic metadata used in templated prompt generation. Each cluster contains multiple topics, and each topic contains comprehensive guidance for LLM-based classification.

### Two-Level Hierarchy

```
Cluster (5 total)
├── Metadata (definition, evaluation axis, ambiguities)
└── Topics (3-5 per cluster)
    ├── Definition & scope
    ├── Examples & counter-examples
    ├── Inclusion/exclusion rules
    ├── Critical disambiguation rules
    ├── Keywords
    └── Sub-elements
```

---

## Root Level: Cluster Structure

### `cluster` Object (Required)

**Purpose:** Cluster-level metadata describing the semantic boundary and organizational structure.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `name` | string | Yes | Cluster name (e.g., "Products & Services") |
| `definition` | string | Yes | Semantic definition of the cluster's scope |
| `boundary` | string | Yes | Clear statement of what's IN vs OUT of this cluster |
| `evaluation_axis` | string | Yes | The primary evaluation question (e.g., "Is it comfortable? Is it welcoming?") |
| `topics_count` | integer | Yes | Number of topics in this cluster |
| `ambiguities` | array | No | Known disambiguation challenges (see Ambiguity Object) |
| `subcategories` | array | No | Optional organizational sub-groupings |
| `key_*_aspects` | array | No | Domain-specific aspects to monitor (e.g., `key_products`, `key_technology`) |
| `related_disambiguation` | array | No | References to boundary case documentation files |

### Ambiguity Object

Describes known ambiguities and how to resolve them.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | integer | Yes | Unique identifier within cluster |
| `name` | string | Yes | Ambiguity name (e.g., "Venue vs Location") |
| `description` | string | Yes | What makes this ambiguous |
| `resolution` | string | Yes | How to disambiguate (decision rule) |

### Example Cluster Object

```json
{
  "cluster": {
    "name": "Venue & Hospitality",
    "definition": "Physical environment, comfort, facilities...",
    "boundary": "Feedback about conference facility itself...",
    "evaluation_axis": "Is it comfortable? Is it welcoming?",
    "topics_count": 4,
    "ambiguities": [
      {
        "id": 1,
        "name": "Conference Venue vs Location (City)",
        "description": "Both address physical environment...",
        "resolution": "Distinguish by what aspect is evaluated..."
      }
    ],
    "subcategories": ["Facility & Infrastructure", "Accommodations"],
    "related_disambiguation": ["venue_vs_location.md"]
  }
}
```

---

## Topic Level: Topic Structure

### `topics` Array (Required)

Array of topic objects. Each topic defines a single classification target.

### Topic Object Fields

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `name` | string | Yes | Topic name (e.g., "Praise of Products and/or Services") |
| `definition` | string | Yes | Clear semantic definition of the topic |
| `order` | integer | Yes | Display order (1-N within cluster) |
| `sentiment_tendency` | string | No | Expected sentiment direction (e.g., "positive", "negative", "positive/negative") |
| `sub_elements` | array | No | Optional hierarchical breakdown (max 5 elements) |
| `includes` | array | Yes | Explicit inclusion guidance (5-10 items) |
| `excludes` | array | Yes | Explicit exclusion guidance with target topic (5-10 items) |
| `keywords` | array | Yes | Keywords for pattern matching (8-15 items) |
| `examples` | array | Yes | Annotated examples (4-6 items, see Example Object) |
| `counter_examples` | array | Yes | Negative examples with explanations (3-5 items) |
| `critical_rules` | array | Yes | Structured disambiguation rules (2-6 items, see Rule Object) |

### Example Object

```json
{
  "comment": "Full original comment text",
  "excerpt": "Extracted span from comment",
  "reasoning": "Why this excerpt belongs to this topic",
  "sentiment": "positive|negative|neutral|mixed"
}
```

**Fields:**
- `comment` (string, required): The full example comment from the golden dataset
- `excerpt` (string, required): The specific span being classified
- `reasoning` (string, required): Explanation of why this classification applies
- `sentiment` (string, required): One of: `positive`, `negative`, `neutral`, `mixed`

### Counter-Example Object

```json
{
  "comment": "Example that should NOT be classified here",
  "reason": "Why this should be classified elsewhere"
}
```

**Fields:**
- `comment` (string, required): Example comment that might be confused with this topic
- `reason` (string, required): Explanation of the correct classification and why

### Critical Rule Object

Structured disambiguation rules for hard decisions.

```json
{
  "rule_id": 1,
  "title": "Short title of the rule",
  "description": "Detailed explanation of the decision logic",
  "example_positive": "Example showing correct classification",
  "example_negative": "Counter-example showing incorrect classification"
}
```

**Fields:**
- `rule_id` (integer, required): Unique within topic
- `title` (string, required): Short rule title
- `description` (string, required): Detailed explanation
- `example_positive` (string, required): Instance where rule applies correctly
- `example_negative` (string, required): Instance where rule helps avoid error

---

## Complete Topic Example

```json
{
  "name": "Conference Venue",
  "definition": "Building/facility quality, layout, accessibility, comfort...",
  "order": 1,
  "sentiment_tendency": "positive/negative",
  "sub_elements": [
    "Facility Quality",
    "Room Layout & Space",
    "Accessibility"
  ],
  "includes": [
    "Venue facility quality",
    "Building design/layout",
    "Meeting room quality"
  ],
  "excludes": [
    "City as destination → Location (City)",
    "Hotel/lodging quality → Hotel"
  ],
  "keywords": [
    "venue",
    "building",
    "facility",
    "conference center"
  ],
  "examples": [
    {
      "comment": "The venue was spacious and well-organized with excellent meeting rooms.",
      "excerpt": "The venue was spacious and well-organized with excellent meeting rooms",
      "reasoning": "Facility design, space quality, and room quality",
      "sentiment": "positive"
    }
  ],
  "counter_examples": [
    {
      "comment": "The city had great architecture and vibrant culture.",
      "reason": "City appeal/culture → Location (City)"
    }
  ],
  "critical_rules": [
    {
      "rule_id": 1,
      "title": "Venue (Building) vs Location (City)",
      "description": "Venue = conference building/facility. Location = city as destination.",
      "example_positive": "\"The venue had excellent meeting rooms\" → Conference Venue",
      "example_negative": "\"The city was vibrant with attractions\" → Location (City)"
    }
  ]
}
```

---

## Validation Rules

### Cluster-Level Constraints

1. **Exactly one `cluster` object** at root level
2. **Exactly one `topics` array** containing all topics
3. `topics_count` should equal length of `topics` array (informational)
4. Each topic `name` should be unique within cluster
5. `ambiguities` can be: integer (count), empty list, or list of Ambiguity objects
6. `related_disambiguation` can be: list or dict (flexible format for references)

### Topic-Level Constraints

1. **Exactly one `definition`**: Must be clear and comprehensive (50+ characters)
2. **`order` field**: Integers 1-N, no duplicates
3. **`includes` array**: 5-10 items, explicit bullet points
4. **`excludes` array**: 5-10 items, format: "What to exclude → Target topic"
5. **`keywords` array**: 8-15 items, lowercase, space-separated
6. **`examples` array**: 4-6 items, each with comment/excerpt/reasoning/sentiment
7. **`counter_examples` array**: 3-5 items, each with comment/reason
8. **`critical_rules` array**: 2-6 items, structured with rule_id/title/description/examples

### Example-Level Constraints

1. `excerpt` must be substring of `comment` (or very close match)
2. `sentiment` must be one of: `positive`, `negative`, `neutral`, `mixed`
3. `reasoning` must explain the classification logic (not just state the topic)

### Rule-Level Constraints

1. `rule_id` unique within topic (starting at 1)
2. Both `example_positive` and `example_negative` required
3. Examples should show the distinction clearly

---

## Data Types & Formats

### Sentiment Values
- `positive` - Favorable, praise, satisfaction
- `negative` - Unfavorable, complaint, dissatisfaction
- `neutral` - Neither positive nor negative
- `mixed` - Contains both positive and negative aspects

### Text Fields
- Must be non-empty strings
- Comments/excerpts: Use natural language
- Reasoning/descriptions: Concise, clear (1-3 sentences max)
- Keywords: Lowercase, comma/space separated

### Array Fields
- Use JSON arrays `[]`
- Order matters for `examples` (best first)
- Order matters for `keywords` (most common first)
- `critical_rules` ordered by importance (most critical first)

---

## Optional Fields Strategy

- **`sub_elements`**: Include if topic has clear sub-aspects worth tracking
- **`sentiment_tendency`**: Include if topic has a natural sentiment direction
- **`key_*_aspects`**: Include if cluster needs domain-specific guidance
- **`ambiguities`**: Include only if there are known boundary cases
- **`related_disambiguation`**: Include if documented boundary cases exist

---

## Quality Checklist

Before finalizing metadata:

- [ ] Cluster definition is clear and bounded
- [ ] All 5 exclusions have target topic specified
- [ ] Each example has distinct reasoning (not copy-paste)
- [ ] Counter-examples target likely confusions
- [ ] Critical rules address real disambiguation challenges
- [ ] Keywords are representative, not exhaustive
- [ ] Sub-elements are mutually exclusive (if present)
- [ ] Sentiment tendency matches most common use (if specified)

---

## Schema Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-05-11 | Initial schema definition based on handcrafted Phase 1 metadata |

---

## Next Steps

1. **Validation**: Create JSON schema (.json) for automated validation
2. **Pydantic Models**: Create Python models for type-safe loading
3. **Documentation**: Add per-cluster examples
