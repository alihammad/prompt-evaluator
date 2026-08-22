from app.llm.base import LLMProvider
from app.models.responses import EvaluateResponse
from app.services.scorer import DeterministicScorer


class EvaluatorService:
    def __init__(self, provider: LLMProvider, scorer: DeterministicScorer | None = None):
        self.provider = provider
        self.scorer = scorer or DeterministicScorer()

    async def evaluate(self, prompt: str) -> EvaluateResponse:
        semantic = await self.provider.evaluate(prompt)
        overall_score = self.scorer.calculate_score(semantic)
        weaknesses = [issue for dimension in semantic.dimensions.values() for issue in dimension.issues]
        return EvaluateResponse(
            overall_score=overall_score,
            grade=self.scorer.grade(overall_score),
            confidence=self.scorer.confidence(semantic),
            task_type=semantic.task_type,
            dimensions=semantic.dimensions,
            strengths=semantic.strengths,
            weaknesses=weaknesses,
            ambiguities=semantic.ambiguities,
            missing_information=semantic.missing_information,
            recommendations=semantic.recommendations,
        )
