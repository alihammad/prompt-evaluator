import pytest

from app.models.evaluation import DimensionEvaluation, DimensionName, SemanticEvaluation, TaskType
from app.rubrics.default import DEFAULT_WEIGHTS, weights_for
from app.services.scorer import DeterministicScorer, ScoringError


def make_evaluation(score=8.0, task=TaskType.generation, ambiguities=None):
    return SemanticEvaluation(task_type=task, dimensions={name: DimensionEvaluation(score=score, relevant=True, evidence="Evidence", issues=[]) for name in DimensionName}, ambiguities=ambiguities or [])


def test_score_is_deterministic_and_normalized():
    assert DeterministicScorer().calculate_score(make_evaluation()) == 8.0


def test_task_specific_weights_are_valid():
    scorer = DeterministicScorer()
    for task in TaskType:
        scorer.validate_weights(weights_for(task))


def test_invalid_weights_rejected():
    weights = DEFAULT_WEIGHTS.copy()
    weights[DimensionName.context] = .5
    with pytest.raises(ScoringError):
        DeterministicScorer.validate_weights(weights)


@pytest.mark.parametrize(("score", "grade"), [(9.0, "Excellent"), (8.2, "Very Good"), (6.5, "Good"), (5.0, "Needs Improvement"), (4.9, "Poor")])
def test_grades(score, grade):
    assert DeterministicScorer.grade(score) == grade


def test_confidence_decreases_with_ambiguity():
    scorer = DeterministicScorer()
    assert scorer.confidence(make_evaluation(ambiguities=["a", "b"])) < scorer.confidence(make_evaluation())
