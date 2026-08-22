from app.llm.base import LLMProvider
from app.services.evaluator import EvaluatorService


class ImproverService:
    def __init__(self, provider: LLMProvider, evaluator: EvaluatorService):
        self.provider, self.evaluator = provider, evaluator

    async def improve(self, prompt: str) -> tuple[str, list[str]]:
        evaluation = await self.evaluator.evaluate(prompt)
        improved = await self.provider.improve(prompt, evaluation.recommendations)
        return improved, evaluation.recommendations
