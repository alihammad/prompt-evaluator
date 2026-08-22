from enum import Enum

from pydantic import BaseModel, ConfigDict, Field, field_validator


class TaskType(str, Enum):
    question_answering = "question_answering"
    summarization = "summarization"
    transformation = "transformation"
    generation = "generation"
    coding = "coding"
    analysis = "analysis"
    extraction = "extraction"
    classification = "classification"
    planning = "planning"
    agentic_task = "agentic_task"
    other = "other"


class DimensionName(str, Enum):
    task_clarity = "task_clarity"
    context = "context"
    specificity = "specificity"
    goal_intent = "goal_intent"
    constraints = "constraints"
    output_specification = "output_specification"
    examples = "examples"
    robustness = "robustness"


class DimensionEvaluation(BaseModel):
    model_config = ConfigDict(extra="forbid")
    score: float = Field(ge=0, le=10)
    relevant: bool
    evidence: str = Field(min_length=1, max_length=2000)
    issues: list[str] = Field(default_factory=list)


class SemanticEvaluation(BaseModel):
    """Untrusted LLM output, validated before any business logic uses it."""

    model_config = ConfigDict(extra="forbid")
    task_type: TaskType
    dimensions: dict[DimensionName, DimensionEvaluation]
    ambiguities: list[str] = Field(default_factory=list)
    missing_information: list[str] = Field(default_factory=list)
    strengths: list[str] = Field(default_factory=list)
    recommendations: list[str] = Field(default_factory=list)

    @field_validator("dimensions")
    @classmethod
    def all_dimensions_are_present(cls, value: dict[DimensionName, DimensionEvaluation]):
        missing = set(DimensionName) - set(value)
        if missing:
            raise ValueError(f"Missing required dimensions: {sorted(x.value for x in missing)}")
        return value
