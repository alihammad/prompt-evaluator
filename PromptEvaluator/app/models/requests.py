from pydantic import BaseModel, Field


class EvaluateRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=100000)


class ImproveRequest(EvaluateRequest):
    evaluation: dict | None = None
