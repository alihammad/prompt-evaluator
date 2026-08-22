import pytest
from pydantic import ValidationError

from app.models.evaluation import SemanticEvaluation


def test_missing_dimensions_are_rejected():
    with pytest.raises(ValidationError):
        SemanticEvaluation.model_validate({"task_type": "coding", "dimensions": {}})


def test_malformed_model_response_is_rejected():
    with pytest.raises(ValidationError):
        SemanticEvaluation.model_validate({"task_type": "not-a-task", "dimensions": {}})
