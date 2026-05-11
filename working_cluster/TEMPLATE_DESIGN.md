# Template Design: Prompt Generation System

**Date:** 2026-05-11  
**Version:** 1.0  
**Status:** Design & Specification  

---

## Overview

This document describes the templated prompt generation system for the two-stage classification pipeline.

### Problem Statement

Before templating: Handcrafting and maintaining 7+ classification prompts (1 Stage 1 routing + 5 Stage 2 per-cluster) is error-prone and hard to keep consistent.

After templating: Define metadata once → auto-generate all prompts with consistency.

### Solution Architecture

```
Metadata Files (5 clusters × 1 file each)
    ↓
Jinja2 Templates (2: Stage 1 + Stage 2)
    ↓
Template Engine (Python)
    ↓
Generated Prompts (1 Stage 1 + 5 Stage 2)
```

---

## Two-Stage Pipeline

### Stage 1: Cluster Routing

**Input:** Raw comment  
**Output:** Which clusters are relevant?  
**Prompt:** `templates/stage1_routing.md` → `prompts/stage1_routing.py`  
**Generated once, reused for all comments**

```python
def stage1_routing_prompt(comment: str) -> str:
    """Route comment to relevant clusters."""
    return """
    You are an expert conference feedback analyzer...
    
    CLUSTERS:
    - Products & Services
    - Technology & Tools
    - Conference Operations
    - Venue & Hospitality
    - People
    
    [Critical distinctions, examples, JSON schema...]
    """
```

### Stage 2: Topic Classification (Per-Cluster)

**Input:** Comment + routed cluster(s)  
**Output:** Which specific topics within cluster?  
**Prompts:** 5 templates (one per cluster) → 5 .py files  
**Generated once per cluster, selected based on Stage 1 output**

```python
def products_and_services_prompt(comment: str) -> str:
    """Extract Products & Services topics from comment."""
    return """
    You are an expert conference feedback analyzer...
    
    ELEMENTS TO IDENTIFY:
    - Praise of Products and/or Services
    - Complaints of Products and/or Services
    - Intent to Buy Products and/or Services
    - Intent to Leave Products and/or Services
    
    [Critical rules, examples, JSON schema...]
    """
```

---

## Template System Design

### Core Components

#### 1. Metadata Files (Already Created)

Located in `metadata/`:
```
products_and_services.json
technology_and_tools.json
conference_operations.json
venue_and_hospitality.json
people.json
```

Each contains:
- **Cluster-level**: name, definition, boundary, evaluation_axis, ambiguities, subcategories, key_* fields
- **Topic-level** (array): name, definition, examples, counter_examples, critical_rules, includes, excludes, keywords

#### 2. Template Files (This Phase)

Located in `templates/`:

**`stage1_routing.md`**
- Input: All 5 cluster metadata files
- Output: Variables and placeholders for Stage 1 prompt
- Examples of substitution logic
- JSON schema template

**`stage2_classification.md`**
- Input: Single cluster metadata file
- Output: Variables and placeholders for per-cluster Stage 2 prompt
- Examples for each cluster
- JSON schema template

#### 3. Template Engine (Phase 4)

Implements:
- Load metadata files
- Substitute variables into templates
- Generate complete prompts
- Validate generated prompts
- Output to `prompts/` folder

---

## Template Variables

### Global Variables

| Variable | Type | Purpose | Example |
|----------|------|---------|---------|
| `{{COMMENT}}` | string | User input comment | "The WiFi was slow..." |

### Cluster Variables (Stage 1)

| Variable | Type | Purpose | Example |
|----------|------|---------|---------|
| `{{CLUSTERS}}` | array | All 5 clusters | ClusterMetadata objects |
| `{{AMBIGUITIES}}` | array | All ambiguities from all clusters | Ambiguity objects |
| `{{EXAMPLES}}` | array | Best examples from all topics | Example objects |
| `{{name}}` | string | Cluster name | "Products & Services" |
| `{{definition}}` | string | Cluster definition | "Feedback about company's..." |
| `{{subcategories}}` | array | Optional sub-groupings | ["Feature", "Performance", ...] |
| `{{keywords_string}}` | string | Comma-separated keywords | "great, love, excellent, ..." |

### Topic Variables (Stage 2)

| Variable | Type | Purpose | Example |
|----------|------|---------|---------|
| `{{CLUSTER_NAME}}` | string | Current cluster name | "Products & Services" |
| `{{TOPICS}}` | array | All topics in cluster | Topic objects |
| `{{CRITICAL_RULES}}` | array | All rules from all topics | CriticalRule objects |
| `{{EXAMPLES}}` | array | Best examples per cluster | Example objects |
| `{{COUNTER_EXAMPLES}}` | array | Counter-examples per cluster | CounterExample objects |
| `{{name}}` | string | Topic name | "Praise of Products..." |
| `{{definition}}` | string | Topic definition | "Positive feedback..." |
| `{{includes}}` | array | Inclusion guidance | ["Product features", ...] |
| `{{excludes}}` | array | Exclusion guidance | ["Staff eval...", ...] |
| `{{keywords}}` | array | Keywords for topic | ["great", "love", ...] |
| `{{sub_elements}}` | array | Sub-aspects of topic | ["Feature", "Performance", ...] |

---

## Templating Approaches

### Option A: Jinja2 (Recommended)

**Pros:** Full conditional logic, loops, filters, flexible

**Cons:** Requires Jinja2 dependency

**Example:**
```jinja2
KEY PATTERNS:
{% for cluster in CLUSTERS %}
  {{ cluster.name|upper }}: {{ cluster.key_products|join(', ') }}
{% endfor %}
```

**Setup:**
```bash
pip install jinja2
```

**Usage:**
```python
from jinja2 import Template
from metadata.models import load_metadata

# Load metadata
clusters = [load_metadata(f) for f in cluster_files]

# Load template
with open('templates/stage1_routing.md') as f:
    template = Template(f.read())

# Render
prompt = template.render(CLUSTERS=clusters, AMBIGUITIES=all_ambiguities, ...)
```

### Option B: Python String Formatting

**Pros:** No dependencies, simple

**Cons:** Limited logic, string building gets messy

**Example:**
```python
def generate_stage1(clusters, ambiguities, examples):
    clusters_section = "\n".join([
        f"**{c.name}**\n{c.definition}\n"
        for c in clusters
    ])
    
    keywords_section = "\n".join([
        f"{c.name.upper()}: {', '.join(c.key_products)}"
        for c in clusters
    ])
    
    template = f"""
    CLUSTERS:
    {clusters_section}
    
    KEY PATTERNS:
    {keywords_section}
    
    [... etc ...]
    """
    
    return template
```

### Option C: f-strings with Functions

**Pros:** Clean, readable, embeds logic

**Cons:** Less reusable, template logic in code

**Example:**
```python
def stage1_routing_prompt(comment, clusters_list, ambiguities_list, examples_list):
    """Generate Stage 1 routing prompt from metadata."""
    
    def format_clusters():
        return "\n".join([
            f"**{c.name}**\n{c.definition}"
            for c in clusters_list
        ])
    
    def format_keywords():
        return "\n".join([
            f"{c.name.upper()}: {', '.join(c.key_products or [])}"
            for c in clusters_list
        ])
    
    return f"""
    You are an expert conference feedback analyzer...
    
    CLUSTERS:
    {format_clusters()}
    
    KEY PATTERNS:
    {format_keywords()}
    """
```

---

## Recommendation: Jinja2 Approach

Use Jinja2 for these reasons:

1. **Separation of concerns**: Templates separate from logic
2. **Reusability**: Same template can be used in different contexts
3. **Flexibility**: Easy to add sections without code changes
4. **Testing**: Templates can be tested independently
5. **Maintenance**: Easier to update prompts without touching code

---

## Generation Workflow

### Step 1: Load Metadata

```python
from metadata.models import load_metadata

clusters = {
    "products_and_services": load_metadata("metadata/products_and_services.json"),
    "technology_and_tools": load_metadata("metadata/technology_and_tools.json"),
    "conference_operations": load_metadata("metadata/conference_operations.json"),
    "venue_and_hospitality": load_metadata("metadata/venue_and_hospitality.json"),
    "people": load_metadata("metadata/people.json"),
}
```

### Step 2: Load Templates

```python
from jinja2 import Environment, FileSystemLoader

env = Environment(loader=FileSystemLoader('templates'))
stage1_template = env.get_template('stage1_routing.md')
stage2_template = env.get_template('stage2_classification.md')
```

### Step 3: Prepare Variables for Stage 1

```python
# Collect all clusters
clusters_list = list(clusters.values())

# Collect all ambiguities
all_ambiguities = []
for c in clusters_list:
    all_ambiguities.extend(c.cluster.ambiguities or [])

# Collect best examples (2-3 per cluster)
all_examples = []
for c in clusters_list:
    for topic in c.topics[:2]:  # First 2 topics
        if topic.examples:
            all_examples.extend(topic.examples[:2])  # First 2 examples
```

### Step 4: Render Stage 1 Prompt

```python
stage1_prompt = stage1_template.render(
    CLUSTERS=clusters_list,
    AMBIGUITIES=all_ambiguities,
    EXAMPLES=all_examples,
)
```

### Step 5: Render Stage 2 Prompts (5 times, once per cluster)

```python
for cluster_name, cluster_data in clusters.items():
    # Prepare variables
    topics_list = cluster_data.topics
    
    # Collect all rules from all topics
    all_rules = []
    for topic in topics_list:
        all_rules.extend(topic.critical_rules)
    
    # Collect examples from topics
    topic_examples = []
    for topic in topics_list:
        topic_examples.extend(topic.examples)
    
    # Collect counter-examples
    counter_examples = []
    for topic in topics_list:
        counter_examples.extend(topic.counter_examples)
    
    # Render
    stage2_prompt = stage2_template.render(
        CLUSTER_NAME=cluster_data.cluster.name,
        TOPICS=topics_list,
        CRITICAL_RULES=all_rules,
        EXAMPLES=topic_examples,
        COUNTER_EXAMPLES=counter_examples,
    )
    
    # Write to file
    with open(f"prompts/{cluster_name}.py", "w") as f:
        f.write(f'"""{cluster_data.cluster.name} Classification Prompt"""\n\n')
        f.write(f'def {cluster_name}_prompt(comment: str) -> str:\n')
        f.write(f'    """Extract {cluster_data.cluster.name} topics from comment."""\n')
        f.write(f'    return """{stage2_prompt}"""\n')
```

### Step 6: Write Stage 1 Prompt

```python
with open("prompts/stage1_routing.py", "w") as f:
    f.write('"""Stage 1 Cluster Routing Prompt"""\n\n')
    f.write('def stage1_routing_prompt(comment: str) -> str:\n')
    f.write('    """Route comment to relevant clusters."""\n')
    f.write(f'    return """{stage1_prompt}"""\n')
```

### Step 7: Validate Generated Prompts

```python
# Check that all clusters are represented
for cluster_name in clusters.keys():
    assert os.path.exists(f"prompts/{cluster_name}.py"), f"Missing {cluster_name}.py"

# Check that prompts contain expected keywords
with open("prompts/stage1_routing.py") as f:
    content = f.read()
    for cluster_name in clusters.keys():
        assert clusters[cluster_name].cluster.name in content, \
            f"Cluster {cluster_name} not in Stage 1 prompt"
```

---

## Validation Checks

After generation, validate:

1. **Completeness**
   - [ ] Stage 1 prompt lists all 5 clusters
   - [ ] Stage 1 prompt includes all ambiguities
   - [ ] Each Stage 2 prompt includes all topics for that cluster
   - [ ] Each Stage 2 prompt includes all critical rules for that cluster

2. **Consistency**
   - [ ] All prompts use same format/structure
   - [ ] JSON schemas match expected output format
   - [ ] Examples match metadata structure

3. **Quality**
   - [ ] Prompts are readable and well-formatted
   - [ ] Prompts have good ratio of guidance to examples
   - [ ] No duplicate content across prompts

4. **Correctness**
   - [ ] All topic names match metadata exactly
   - [ ] All keywords are present
   - [ ] All examples can be found in metadata

---

## Prompt Output Format

### Stage 1 Prompt Structure

File: `prompts/stage1_routing.py`

```python
"""Stage 1 Cluster Routing Prompt"""

def stage1_routing_prompt(comment: str) -> str:
    """Route comment to relevant clusters.
    
    Args:
        comment: The comment text to classify
    
    Returns:
        The complete prompt string ready for LLM
    
    Accepts: Raw comment text
    Returns: JSON with cluster classifications
    """
    return """
    [Full generated prompt]
    """

def main():
    """Example usage."""
    comment = "The WiFi was slow but the staff were helpful."
    prompt = stage1_routing_prompt(comment)
    # Pass prompt to LLM, parse JSON response
```

### Stage 2 Prompt Structure (Per-Cluster)

Files: `prompts/products_and_services.py`, etc.

```python
"""Products & Services Topic Classification Prompt"""

def products_and_services_prompt(comment: str) -> str:
    """Extract Products & Services topics from comment.
    
    Args:
        comment: The comment text to classify
    
    Returns:
        The complete prompt string ready for LLM
    
    Expects: Comments pre-routed to Products & Services cluster
    Returns: JSON with topic classifications
    """
    return """
    [Full generated prompt]
    """

def main():
    """Example usage."""
    comment = "The product's features are great but it's slow."
    prompt = products_and_services_prompt(comment)
    # Pass prompt to LLM, parse JSON response
```

---

## Integration Points

### Integration with Metadata System

```
metadata/
├── schema.json          ← Validates metadata files
├── models.py            ← Loads metadata into Python objects
└── validate_metadata.py ← Checks metadata quality

templates/
├── stage1_routing.md    ← Jinja2 template for Stage 1
└── stage2_classification.md ← Jinja2 template for Stage 2

scripts/
└── generate_prompts.py  ← Combines metadata + templates → prompts

prompts/
├── stage1_routing.py    ← Generated Stage 1 prompt
├── products_and_services.py    ← Generated Stage 2 prompts (5 total)
├── technology_and_tools.py
├── conference_operations.py
├── venue_and_hospitality.py
└── people.py
```

### Integration with Classification Pipeline

```python
# In main classification script:
from prompts import stage1_routing
from prompts import products_and_services, technology_and_tools, ...

def classify_comment(comment):
    # Stage 1: Route to clusters
    stage1_prompt = stage1_routing.stage1_routing_prompt(comment)
    clusters = llm.classify(stage1_prompt)  # Get cluster assignments
    
    # Stage 2: Classify within clusters
    for cluster_name in clusters:
        stage2_func = globals()[f"{cluster_name}_prompt"]
        stage2_prompt = stage2_func(comment)
        topics = llm.classify(stage2_prompt)  # Get topic assignments
        
        results[cluster_name] = topics
    
    return results
```

---

## Extensibility & Maintenance

### Adding a New Cluster

1. Create metadata file: `metadata/new_cluster.json`
2. Validate: `python metadata/validate_metadata.py`
3. Regenerate all prompts: `python scripts/generate_prompts.py`
4. Done! New Stage 2 prompt automatically created

### Updating Topic Definition

1. Edit topic in metadata file (e.g., `metadata/products_and_services.json`)
2. Validate: `python metadata/validate_metadata.py`
3. Regenerate prompts: `python scripts/generate_prompts.py`
4. Stage 2 prompt auto-updated with new definition

### Modifying Template Logic

1. Edit template file (e.g., `templates/stage2_classification.md`)
2. Regenerate prompts: `python scripts/generate_prompts.py`
3. All 5 Stage 2 prompts regenerated with new template

---

## Next Steps: Phase 4

Build the template engine (`scripts/generate_prompts.py`) that:
1. Loads all metadata files
2. Loads Jinja2 templates
3. Renders Stage 1 prompt
4. Renders 5 Stage 2 prompts
5. Validates all generated prompts
6. Writes to `prompts/` folder
7. Creates summary report

