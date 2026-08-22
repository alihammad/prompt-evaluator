from app.models.evaluation import DimensionName, SemanticEvaluation
from app.rubrics.default import GRADES, weights_for


class ScoringError(ValueError):
    pass


class DeterministicScorer:
    def calculate_score(self, evaluation: SemanticEvaluation) -> float:
        weights = weights_for(evaluation.task_type)
        self.validate_weights(weights)
        return round(sum(evaluation.dimensions[name].score * weight for name, weight in weights.items()), 1)

    @staticmethod
    def validate_weights(weights: dict[DimensionName, float]) -> None:
        if set(weights) != set(DimensionName) or any(weight < 0 for weight in weights.values()):
            raise ScoringError("Weights must be non-negative and include every dimension.")
        if abs(sum(weights.values()) - 1) > 0.00001:
            raise ScoringError("Weights must sum to 1.0.")

    @staticmethod
    def grade(score: float) -> str:
        score = max(0, min(10, score))
        return next(label for threshold, label in GRADES if score >= threshold)

    @staticmethod
    def confidence(evaluation: SemanticEvaluation) -> float:
        # Completeness and ambiguity are transparent deterministic proxies, not model certainty.
        complete = sum(bool(item.evidence.strip()) for item in evaluation.dimensions.values()) / len(DimensionName)
        ambiguity_penalty = min(.35, .05 * (len(evaluation.ambiguities) + len(evaluation.missing_information)))
        issue_penalty = min(.15, .01 * sum(len(item.issues) for item in evaluation.dimensions.values()))
        return round(max(.1, min(1, .55 + .30 * complete - ambiguity_penalty - issue_penalty)), 2)
