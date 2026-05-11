# Implementation Plan: Templated Prompt Generation for Topic Classification

**Date:** 2026-05-11  
**Status:** Planning Phase  
**Goal:** Build a metadata-driven, template-based prompt generation system for the 5 working clusters

---

## Vision

Create a **classification system where annotators define metadata once, and prompts auto-generate** with minimal manual tweaking.

### Two-Stage Classification Pipeline

```
Stage 1: Category Routing
  Input: Raw comment
  Output: Which clusters are relevant? (routed excerpts + sentiment)
  Efficiency: Fast, broad filtering
  
  ↓
  
Stage 2: Element/Topic Classification
  Input: Comment + routed clusters
  Output: Which specific topics within those clusters? (detailed excerpts + reasoning)
  Precision: Detailed, focused
  
  ↓
  
Output: Structured JSON with topic assignments + sentiment + reasoning
```

### Metadata-Driven Architecture

```
Annotator Input
  ↓
Structured Metadata (JSON/YAML)
  - Cluster definition
  - Topics within cluster
  - Examples & counter-examples
  - Keywords, rules, distinctions
  ↓
Prompt Template
  (parameterized prompt skeleton)
  ↓
Generated Prompt
  (production-ready, consistent)
```

---

## Reference Implementations

We examined two existing implementations that inform this design:

### 1. s1v1_category_routing.py (Stage 1)
**File:** `/home/clyde/workspace/repositories/refactor_auto_classifier/svc/classification/classification_v2/prompts/reference/s1v1_category_routing.py`

**Key insights:**
- 6 categories (clusters) with 2-3 sub-aspects each
- Extracted excerpts + sentiment for each aspect
- 9 critical disambiguation rules (A-I)
- Keyword patterns for quick recognition
- Multiple excerpts per comment allowed
- JSON output with: excerpt, reasoning, category, sentiment

**Structure we can learn from:**
- Clear category descriptions with sub-aspects
- INCLUDES/EXCLUDES guidance
- Critical distinctions numbered and explained
- Examples showing exact excerpts and reasoning
- Keyword patterns as quick reference

### 2. event_operations_and_technology.py (Stage 2)
**File:** `/home/clyde/workspace/repositories/refactor_auto_classifier/svc/classification/classification_v3/prompts/event_operations_and_technology.py`

**Key insights:**
- One prompt file per cluster
- 9 elements/topics within the cluster organized by sub-groups
- Pydantic schema for validation
- INCLUDES/EXCLUDES for each element
- 6 critical disambiguation rules specific to this cluster
- Negative examples showing what NOT to extract
- Hierarchy metadata mapping elements to subcategories

**Structure we can learn from:**
- Modular per-cluster prompts
- Detailed INCLUDES/EXCLUDES per topic
- Typed schemas with Literal types for validation
- Hierarchical organization within clusters
- Negative examples as important as positive ones
- Clear rules for tricky decisions

---

## Our 5 Working Clusters

We have 32 topics organized into 5 clusters:

1. **Products & Services** (4 topics)
2. **Technology & Tools** (3 topics)
3. **Conference Operations** (5 topics)
4. **Venue & Hospitality** (4 topics)
5. **People** (5 topics)

All 100% aligned with golden dataset. See `docs/CLUSTER_DEFINITIONS.md` and `schemas/topic_correspondence.json` for details.

---

## Implementation Phases

### Phase 1: Metadata Design & Handcrafting (THIS PLAN)
**Goal:** Define the metadata structure and handcraft it for all 5 clusters

**Activities:**
1. Define metadata schema (what fields does each topic need?)
2. Handcraft metadata for each of the 5 clusters
   - User acts as annotator
   - We work through each cluster together
   - Document decisions and reasoning
3. Validate metadata completeness and consistency

**Deliverables:**
- `metadata_schema.md` — Definition of metadata structure
- `clusters/` folder with one metadata file per cluster:
  - `clusters/products_and_services.json`
  - `clusters/technology_and_tools.json`
  - `clusters/conference_operations.json`
  - `clusters/venue_and_hospitality.json`
  - `clusters/people.json`

**Output format example:**
```json
{
  "cluster": {
    "name": "Products & Services",
    "definition": "...",
    "boundary": "...",
    "evaluation_axis": "..."
  },
  "topics": [
    {
      "name": "Praise of Products and/or Services",
      "definition": "...",
      "includes": ["..."],
      "excludes": ["..."],
      "keywords": ["..."],
      "examples": [
        {
          "comment": "...",
          "excerpt": "...",
          "reasoning": "...",
          "sentiment": "positive"
        }
      ],
      "counter_examples": [...],
      "critical_rules": [...]
    },
    ...
  ]
}
```

---

### Phase 2: Metadata Schema Definition
**Goal:** Formalize the metadata structure

**Activities:**
1. Based on handcrafted metadata, extract the schema
2. Define all required and optional fields
3. Create validation rules
4. Document the schema

**Deliverables:**
- `metadata_schema.md` — Detailed schema documentation
- `metadata_schema.json` — JSON schema for validation

---

### Phase 3: Prompt Template Design
**Goal:** Design templates that auto-generate prompts from metadata

**Activities:**
1. Analyze existing prompts (Stage 1 routing, Stage 2 classification)
2. Extract commonalities and parameterizable parts
3. Design Stage 1 routing template
4. Design Stage 2 classification template (per-cluster)
5. Create placeholder/variable syntax

**Deliverables:**
- `templates/stage1_routing_template.md` — Prompt template with {{ placeholders }}
- `templates/stage2_classification_template.md` — Per-cluster template with {{ placeholders }}
- `TEMPLATE_DESIGN.md` — Documentation of template logic and variables

---

### Phase 4: Template Engine Implementation
**Goal:** Build the system that fills templates with metadata

**Activities:**
1. Create a template engine (Jinja2, custom, etc.)
2. Implement metadata loading
3. Implement prompt generation
4. Add validation and error handling
5. Create CLI or Python API

**Deliverables:**
- `scripts/generate_prompts.py` — Main template engine
- `configs/prompt_generator_config.yaml` — Configuration
- Usage guide and examples

---

### Phase 5: Prompt Validation & Testing
**Goal:** Ensure generated prompts are high quality

**Activities:**
1. Generate all prompts from metadata
2. Compare generated prompts to reference implementations
3. Test generated prompts on golden dataset samples
4. Iterate on templates based on results
5. Document any manual adjustments needed

**Deliverables:**
- Generated prompts in `prompts/` folder
- Test results and comparison report
- Refinement recommendations

---

### Phase 6: Integration & Pipeline
**Goal:** Wire up the full two-stage classification pipeline

**Activities:**
1. Integrate Stage 1 routing prompt
2. Integrate Stage 2 per-cluster classification prompts
3. Create classification orchestration script
4. Test end-to-end on golden dataset
5. Document the full pipeline

**Deliverables:**
- `scripts/classify_comment.py` — Full pipeline orchestrator
- Test results
- Usage documentation

---

## Success Criteria

### Phase 1 (Metadata)
- ✓ Metadata schema is clear and complete
- ✓ All 5 clusters have handcrafted metadata
- ✓ Each topic has: definition, examples, counter-examples, rules
- ✓ Metadata is consistent across clusters

### Phase 2 (Schema)
- ✓ Schema is formally defined
- ✓ All metadata validates against schema
- ✓ Schema documentation is clear

### Phase 3 (Templates)
- ✓ Templates have clear placeholder syntax
- ✓ Templates generate valid prompt structure
- ✓ Templates are flexible enough for all clusters

### Phase 4 (Engine)
- ✓ Engine loads metadata and generates prompts
- ✓ Generated prompts match expected structure
- ✓ Engine handles errors gracefully

### Phase 5 (Validation)
- ✓ Generated prompts produce consistent output
- ✓ Quality matches or exceeds reference prompts
- ✓ Minimal manual adjustments needed

### Phase 6 (Integration)
- ✓ Full pipeline classifies comments end-to-end
- ✓ Output structure is consistent and parseable
- ✓ Pipeline handles edge cases properly

---

## Current State → Next Steps

**Currently:** We have
- ✓ 5 well-defined clusters
- ✓ 32 topics with clear boundaries
- ✓ 5 known ambiguities documented
- ✓ Reference implementations to learn from
- ✓ Golden dataset for validation

**Next:** Phase 1 starts now
- [ ] Define metadata schema
- [ ] Handcraft metadata for Cluster 1 (Products & Services)
- [ ] Handcraft metadata for Cluster 2 (Technology & Tools)
- [ ] Handcraft metadata for Cluster 3 (Conference Operations)
- [ ] Handcraft metadata for Cluster 4 (Venue & Hospitality)
- [ ] Handcraft metadata for Cluster 5 (People)

---

## Files & Folders Structure (After Completion)

```
working_cluster/
├── IMPLEMENTATION_PLAN.md          ← You are here
├── metadata_schema.md              ← Phase 2 output
├── TEMPLATE_DESIGN.md              ← Phase 3 output
│
├── metadata/                       ← Phase 1 output
│   ├── schema.json                 ← Phase 2 output
│   ├── products_and_services.json
│   ├── technology_and_tools.json
│   ├── conference_operations.json
│   ├── venue_and_hospitality.json
│   └── people.json
│
├── templates/                      ← Phase 3 output
│   ├── stage1_routing.md
│   └── stage2_classification.md
│
├── prompts/                        ← Phase 5 output
│   ├── stage1_routing.py
│   ├── products_and_services.py
│   ├── technology_and_tools.py
│   ├── conference_operations.py
│   ├── venue_and_hospitality.py
│   └── people.py
│
├── scripts/                        ← Phase 4 output
│   ├── generate_prompts.py
│   ├── classify_comment.py
│   └── validate_metadata.py
│
├── tests/                          ← Phase 5 output
│   ├── test_metadata.py
│   ├── test_generated_prompts.py
│   └── test_pipeline.py
│
└── docs/                           (existing)
    ├── CLUSTER_DEFINITIONS.md
    ├── DECISION_GUIDE.md
    └── boundary_cases/
```

---

## Key Decisions & Assumptions

1. **Two-stage pipeline:** Stage 1 routes, Stage 2 classifies. This matches reference implementations.

2. **Span-based extraction:** Extract specific excerpts, not just topic labels. More granular and useful.

3. **Metadata-first:** Define metadata once, generate prompts many times. Reduces duplication.

4. **Per-cluster prompts:** One prompt file per cluster (Stage 2). Modular, maintainable.

5. **Pydantic schemas:** Use typed schemas for validation. Ensures data quality.

6. **Golden dataset validation:** Test generated prompts on the 2,780 golden dataset comments.

---

## Open Questions for Phase 1

1. What fields should be in the metadata schema?
   - We'll discover this as we handcraft

2. How detailed should examples be?
   - Should we have multiple examples per topic or is one enough?

3. How many critical rules per topic?
   - Reference implementations have 1-6 per cluster; should topics have their own?

4. Counter-examples: how many and how detailed?
   - Should we focus on "common confusions" or be exhaustive?

5. Keywords: exhaustive list or representative sample?
   - Trade-off between completeness and prompt length

**We'll answer these as we work through Phase 1.**

---

## Timeline

- **Phase 1 (Metadata):** This session(s) - handcraft all 5 clusters
- **Phase 2 (Schema):** Formalize what we created in Phase 1
- **Phase 3 (Templates):** Design template structure
- **Phase 4 (Engine):** Build the code
- **Phase 5 (Validation):** Test and iterate
- **Phase 6 (Integration):** Wire it all together

---

## Questions Before We Start Phase 1?

Ready to begin handcrafting metadata for the 5 clusters, starting with **Products & Services**?

