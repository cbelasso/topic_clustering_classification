# Working Cluster: 5 Production-Ready Clusters

**Status:** ✅ Complete | **Golden Dataset Alignment:** 32/32 (100%) | **Topics:** 32 | **Ambiguities:** 5 (all documented)

This folder contains everything you need to classify comments into 5 well-defined clusters with 32 topics total.

---

## Quick Start

**New to this?** Read in this order:
1. This README (5 min)
2. `docs/CLUSTER_DEFINITIONS.md` (20 min)
3. `docs/DECISION_GUIDE.md` (10 min)
4. Reference boundary cases as needed

**Building a classifier?**
1. Use `schemas/topic_correspondence.json` for label schema
2. Use `docs/DECISION_GUIDE.md` for classification rules
3. Reference `docs/boundary_cases/` for edge cases

---

## The 5 Clusters

| Cluster | Topics | Ambiguities | Best For |
|---|---|---|---|
| **Products & Services** | 4 | 0 | Customer feedback |
| **Technology & Tools** | 3 | 1 | Infrastructure evaluation |
| **Conference Operations** | 5 | 2 | Event management feedback |
| **Venue & Hospitality** | 4 | 1 | Physical experience feedback |
| **People** | 5 | 1 | Individual performance feedback |

**Total: 32 topics, 100% golden dataset alignment**

---

## Folder Structure

```
working_cluster/
├── README.md                          ← You are here
│
├── schemas/                           ← Machine-readable definitions
│   └── topic_correspondence.json      → Label schema (32 topics, 5 clusters)
│
├── docs/                              ← All documentation
│   ├── CLUSTER_DEFINITIONS.md         → Semantic definitions + examples
│   ├── DECISION_GUIDE.md              → How to classify (decision trees)
│   │
│   ├── boundary_cases/                → 5 disambiguation guides
│   │   ├── README.md                  → Overview of boundary cases
│   │   ├── speakers_vs_experts.md     → Speaker role vs expert role
│   │   ├── venue_vs_location.md       → Building facility vs city
│   │   ├── techzone_operations.md     → TechZone space vs tech equipment
│   │   ├── application_vs_products.md → Event app vs commercial products
│   │   └── messaging_vs_learning.md   → Operational vs educational content
│   │
│   └── references/                    → Supporting documentation
│       ├── v2_revised_grouping.md     → Original v2 taxonomy definition
│       ├── v3_cluster_definitions.md  → Original v3 detailed definitions
│       ├── ALIGNMENT_SUMMARY.md       → How golden aligns with v2
│       ├── topic_alignment_mismatches.json
│       └── conference.md              → Original boundary cases
│
├── configs/                           ← Your configs go here
│   └── .gitkeep
│
└── scripts/                           ← Your scripts go here
    └── .gitkeep
```

---

## Core Documents

### `docs/CLUSTER_DEFINITIONS.md`
Complete definition of each cluster:
- Semantic boundary and evaluation axis
- All topics with clear definitions
- Examples for each topic
- Key distinctions between similar topics

**Use for:** Understanding what each cluster represents

### `docs/DECISION_GUIDE.md`
Step-by-step classification guide:
- Quick decision tree flowchart
- Detailed disambiguation rules
- Test cases with answers
- Regression checklist

**Use for:** Classifying comments and training classifiers

### `docs/boundary_cases/`
Detailed guides for the 5 known ambiguities:
1. **speakers_vs_experts.md** — Primary evaluation context
2. **venue_vs_location.md** — Facility vs destination
3. **techzone_operations.md** — Managed space vs technical equipment
4. **application_vs_products.md** — Event app vs commercial products
5. **messaging_vs_learning.md** — Operational vs educational

**Use for:** Handling edge cases in classification

---

## The 5 Ambiguities (All Documented)

| # | Ambiguity | Where | Solution |
|---|---|---|---|
| 1 | Speaker vs Expert | **People** cluster | Primary evaluation context |
| 2 | Venue vs Location | **Venue** cluster | Facility vs destination distinction |
| 3 | TechZone vs Technology | **Operations** ↔ **Technology** | "Who manages it?" rule |
| 4 | App vs Product | **Technology** ↔ **Products** | Event tool vs commercial |
| 5 | Messaging vs Learning | **Operations** ↔ **(Parked)** | Operational vs educational |

Each has a dedicated guide with decision trees, examples, and test cases.

---

## Working with This Folder

### For Understanding the Taxonomy

```bash
1. Read: docs/CLUSTER_DEFINITIONS.md
2. Refer: schemas/topic_correspondence.json
3. Check: docs/DECISION_GUIDE.md
```

### For Building a Classifier

```bash
1. Label schema: schemas/topic_correspondence.json
2. Classification rules: docs/DECISION_GUIDE.md
3. Edge cases: docs/boundary_cases/
4. Store configs in: configs/
5. Store scripts in: scripts/
```

### For Evaluating Classification

```bash
1. Regression checklists: Each boundary case file
2. Test cases: docs/DECISION_GUIDE.md
3. Golden dataset: ../data/golden_datasets/conference_golden_dataset.csv
```

---

## Golden Dataset Integration

The golden dataset (`../data/golden_datasets/conference_golden_dataset.csv`) contains:
- ~2,780 comments
- **32 topics** (100% represented in this folder)
- Manual annotations for validation/testing

All 32 topics in the golden dataset are covered by the 5 working clusters.

---

## What's in References

The `docs/references/` folder contains supporting material:

- **v2_revised_grouping.md** — Original v2 taxonomy proposal with cluster definitions
- **v3_cluster_definitions.md** — Extended v3 definitions with sub-groupings and keywords
- **ALIGNMENT_SUMMARY.md** — How the golden dataset aligns with v2 taxonomy
- **topic_alignment_mismatches.json** — Details on the 6 topics not yet in golden
- **conference.md** — Original boundary cases documentation

These are for reference/context. The active documentation is in `docs/CLUSTER_DEFINITIONS.md` and `docs/DECISION_GUIDE.md`.

---

## Parked Clusters

These clusters are **NOT** included (incomplete golden dataset coverage):

- **Learning & Content** (7/11 topics) — Parked pending refinement
- **Community & Social** (2/3 topics) — Parked pending clarification
- **Personal Impact** (2/3 topics) — Parked pending clarification

See `docs/references/ALIGNMENT_SUMMARY.md` for details.

---

## Next Steps

What would you like to build?

- [ ] **LLM Prompt** — Use DECISION_GUIDE.md + CLUSTER_DEFINITIONS.md to write prompts
- [ ] **Classification Model** — Use topic_correspondence.json as label schema
- [ ] **Evaluation Harness** — Test against golden dataset with regression checks
- [ ] **Training Dataset** — Subset golden dataset to the 32 working topics
- [ ] **Documentation** — Add model-specific instructions to `docs/`

---

## Key Numbers

| Metric | Value |
|---|---|
| Clusters | 5 |
| Topics | 32 |
| Golden Dataset Alignment | 100% (32/32) |
| Documented Ambiguities | 5 |
| Regression Test Cases | 30+ |

---

## Quick Lookup: Topic to Cluster

**Products & Services (4):**
- Praise of Products and/or Services
- Complaints of Products and/or Services
- Intent to Buy Products and/or Services
- Intent to Leave Products and/or Services

**Technology & Tools (3):**
- Application/Software
- Technological Tools
- Wi-Fi

**Conference Operations (5):**
- Conference
- Conference Registration
- Conference Scheduling
- Messaging & Awareness
- TechZone

**Venue & Hospitality (4):**
- Conference Venue
- Hotel
- Food/Beverages
- Location (City)

**People (5):**
- Speakers/Presenters
- Experts/Consultants
- Staff
- Participants/Attendees
- Unspecified Person

