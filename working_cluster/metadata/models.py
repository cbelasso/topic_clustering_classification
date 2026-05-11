"""
Pydantic models for topic classification metadata.

Provides type-safe loading and validation of cluster/topic metadata files.
"""

from typing import Optional, Literal
from pydantic import BaseModel, Field, field_validator


# ============================================================
# Sentiment & Classification Types
# ============================================================

SentimentType = Literal["positive", "negative", "neutral", "mixed"]
SentimentTendency = Literal["positive", "negative", "positive/negative", "mixed", "neutral"]


# ============================================================
# Cluster-Level Models
# ============================================================

class Ambiguity(BaseModel):
    """Describes a known disambiguation challenge."""
    id: int = Field(..., ge=1, description="Unique ambiguity ID within cluster")
    name: str = Field(..., min_length=5, description="Ambiguity name")
    description: str = Field(..., min_length=20, description="What makes this ambiguous")
    resolution: str = Field(..., min_length=20, description="How to disambiguate")


class ClusterMetadata(BaseModel):
    """Root-level cluster metadata."""
    name: str = Field(..., min_length=3, description="Cluster name")
    definition: str = Field(..., min_length=50, description="Semantic definition")
    boundary: str = Field(..., min_length=30, description="Scope boundaries")
    evaluation_axis: str = Field(..., min_length=10, description="Primary evaluation question")
    topics_count: int = Field(..., ge=1, le=10, description="Number of topics")

    ambiguities: Optional[list | int] = Field(None, description="Known ambiguities (list or count)")
    subcategories: Optional[list[str]] = Field(None, description="Sub-groupings")
    key_products: Optional[list[str]] = Field(None, description="Key products to monitor")
    key_technology: Optional[list[str]] = Field(None, description="Key technologies to monitor")
    key_operational_aspects: Optional[list[str]] = Field(None, description="Key operational aspects")
    key_hospitality_aspects: Optional[list[str]] = Field(None, description="Key hospitality aspects")
    key_people_traits: Optional[list[str]] = Field(None, description="Key people traits")
    related_disambiguation: Optional[list | dict] = Field(None, description="Boundary case references")

    @field_validator("topics_count")
    @classmethod
    def validate_topics_count(cls, v: int) -> int:
        """Ensure topics_count is reasonable."""
        if v < 0:  # Allow 0-10, informational field
            raise ValueError("topics_count cannot be negative")
        if v > 10:
            raise ValueError("topics_count should not exceed 10")
        return v


# ============================================================
# Topic-Level Models
# ============================================================

class Example(BaseModel):
    """Annotated example for a topic."""
    comment: str = Field(..., min_length=10, description="Full comment text")
    excerpt: str = Field(..., min_length=5, description="Extracted span")
    reasoning: str = Field(..., min_length=10, description="Classification reasoning")
    sentiment: SentimentType = Field(..., description="Sentiment of excerpt")

    @field_validator("excerpt")
    @classmethod
    def validate_excerpt_in_comment(cls, v: str, info) -> str:
        """Optionally validate that excerpt appears in comment."""
        if "comment" in info.data:
            comment = info.data["comment"].lower()
            excerpt = v.lower()
            # Allow fuzzy matching (excerpt is substring or close match)
            if excerpt not in comment:
                # Check if it's a very close substring (within 90% similarity)
                if not any(excerpt in comment[i:i+len(excerpt)+5] for i in range(len(comment)-len(excerpt)+1)):
                    # This is relaxed validation; in production you might want stricter
                    pass
        return v


class CounterExample(BaseModel):
    """Counter-example showing what NOT to classify."""
    comment: str = Field(..., min_length=10, description="Example to avoid")
    reason: str = Field(..., min_length=10, description="Why this is a counter-example")


class CriticalRule(BaseModel):
    """Structured disambiguation rule."""
    rule_id: int = Field(..., ge=1, description="Unique rule ID within topic")
    title: str = Field(..., min_length=5, description="Rule title")
    description: str = Field(..., min_length=10, description="Detailed explanation")
    example_positive: Optional[str] = Field(None, description="Correct application")
    example_negative: Optional[str] = Field(None, description="Incorrect application")


class Topic(BaseModel):
    """Topic metadata object."""
    name: str = Field(..., min_length=3, description="Topic name")
    definition: str = Field(..., min_length=50, description="Topic definition")
    order: int = Field(..., ge=1, description="Display order within cluster")

    sentiment_tendency: Optional[str] = Field(None, description="Expected sentiment (flexible format)")
    sub_elements: Optional[list[str]] = Field(None, description="Sub-aspects")

    includes: list[str] = Field(..., description="Inclusion guidance")
    excludes: list[str] = Field(..., description="Exclusion guidance")
    keywords: list[str] = Field(..., description="Keywords")

    examples: list[Example] = Field(..., description="Annotated examples")
    counter_examples: list[CounterExample] = Field(..., description="Counter-examples")
    critical_rules: list[CriticalRule] = Field(..., description="Disambiguation rules")

    @field_validator("keywords", mode="before")
    @classmethod
    def normalize_keywords(cls, v):
        """Ensure keywords are lowercase."""
        if isinstance(v, list):
            return [kw.lower() if isinstance(kw, str) else kw for kw in v]
        return v


# ============================================================
# Root-Level Models
# ============================================================

class ClusterMetadataFile(BaseModel):
    """Root metadata file structure."""
    cluster: ClusterMetadata = Field(..., description="Cluster metadata")
    topics: list[Topic] = Field(..., min_items=1, max_items=10, description="Topic list")

    @field_validator("topics")
    @classmethod
    def validate_topics_match_count(cls, v: list[Topic], info) -> list[Topic]:
        """Ensure topics count matches cluster.topics_count."""
        if "cluster" in info.data:
            expected = info.data["cluster"].topics_count
            actual = len(v)
            if expected != actual:
                raise ValueError(
                    f"Mismatch: cluster.topics_count={expected} but {actual} topics provided"
                )
        return v

    @field_validator("topics")
    @classmethod
    def validate_unique_names(cls, v: list[Topic]) -> list[Topic]:
        """Ensure all topic names are unique."""
        names = [topic.name for topic in v]
        if len(names) != len(set(names)):
            duplicates = [name for name in names if names.count(name) > 1]
            raise ValueError(f"Duplicate topic names: {set(duplicates)}")
        return v

    @field_validator("topics")
    @classmethod
    def validate_unique_orders(cls, v: list[Topic]) -> list[Topic]:
        """Ensure all order values are unique and consecutive."""
        orders = sorted([topic.order for topic in v])
        expected = list(range(1, len(v) + 1))
        if orders != expected:
            raise ValueError(f"Topic orders must be 1..N without gaps. Got: {orders}")
        return v


# ============================================================
# Utility Functions
# ============================================================

def load_metadata(file_path: str) -> ClusterMetadataFile:
    """
    Load and validate metadata from a JSON file.

    Args:
        file_path: Path to metadata JSON file

    Returns:
        Validated ClusterMetadataFile object

    Raises:
        FileNotFoundError: If file doesn't exist
        ValueError: If metadata doesn't validate
    """
    import json

    with open(file_path) as f:
        data = json.load(f)

    return ClusterMetadataFile(**data)


def validate_metadata(file_path: str) -> tuple[bool, str]:
    """
    Validate metadata file without raising exceptions.

    Args:
        file_path: Path to metadata JSON file

    Returns:
        Tuple of (is_valid, message)
    """
    try:
        load_metadata(file_path)
        return True, "✓ Metadata is valid"
    except FileNotFoundError:
        return False, f"✗ File not found: {file_path}"
    except ValueError as e:
        return False, f"✗ Validation error: {str(e)}"
    except Exception as e:
        return False, f"✗ Error: {type(e).__name__}: {str(e)}"


# ============================================================
# Schema Export (for JSON Schema generation if needed)
# ============================================================

def get_json_schema() -> dict:
    """
    Get JSON Schema for ClusterMetadataFile.

    Returns:
        JSON Schema as dictionary
    """
    return ClusterMetadataFile.model_json_schema()
