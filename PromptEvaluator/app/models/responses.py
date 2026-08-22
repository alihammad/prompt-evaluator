from pydantic import BaseModel, Field

from app.models.evaluation import DimensionEvaluation, DimensionName, TaskType


class EvaluateResponse(BaseModel):
    overall_score: float = Field(ge=0, le=10)
    grade: str
    confidence: float = Field(ge=0, le=1)
    task_type: TaskType
    dimensions: dict[DimensionName, DimensionEvaluation]
    strengths: list[str]
    weaknesses: list[str]
    ambiguities: list[str]
    missing_information: list[str]
    recommendations: list[str]


class ImproveResponse(BaseModel):
    improved_prompt: str
    changes: list[str]
