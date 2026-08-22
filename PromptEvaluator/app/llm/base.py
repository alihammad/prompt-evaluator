from abc import ABC, abstractmethod

from app.models.evaluation import SemanticEvaluation


class LLMProviderError(RuntimeError):
    """A provider failed before producing a valid semantic evaluation."""


class LLMProvider(ABC):
    @abstractmethod
    async def evaluate(self, prompt: str) -> SemanticEvaluation:
        raise NotImplementedError

    @abstractmethod
    async def improve(self, prompt: str, recommendations: list[str]) -> str:
        raise NotImplementedError
