"""Predictable offline provider for local development only; not a quality substitute for an LLM."""

from app.llm.base import LLMProvider
from app.models.evaluation import DimensionEvaluation, DimensionName, SemanticEvaluation, TaskType


class MockProvider(LLMProvider):
    async def evaluate(self, prompt: str) -> SemanticEvaluation:
        text = prompt.lower()
        if any(word in text for word in ("python", "code", "api", "function", "bug")):
            task = TaskType.coding
        elif any(word in text for word in ("summarize", "summary")):
            task = TaskType.summarization
        elif any(word in text for word in ("translate", "convert", "rewrite")):
            task = TaskType.transformation
        elif any(word in text for word in ("analyze", "compare", "evaluate")):
            task = TaskType.analysis
        else:
            task = TaskType.generation
        has_format = any(word in text for word in ("json", "table", "bullet", "format", "markdown"))
        has_constraints = any(word in text for word in ("must", "only", "under", "without", "do not"))
        has_examples = "example" in text or "e.g." in text
        has_context = len(prompt.split()) > 25
        base = min(8.0, 3.0 + len(prompt.split()) / 18)
        values = {
            DimensionName.task_clarity: min(9.0, base + 1), DimensionName.context: 7.0 if has_context else 4.5,
            DimensionName.specificity: base, DimensionName.goal_intent: min(9.0, base + .5),
            DimensionName.constraints: 7.0 if has_constraints else 5.0, DimensionName.output_specification: 8.0 if has_format else 4.5,
            DimensionName.examples: 8.0 if has_examples else 6.5, DimensionName.robustness: 7.0 if has_constraints else 5.5,
        }
        dimensions = {name: DimensionEvaluation(score=round(score, 1), relevant=not (name == DimensionName.examples and task == TaskType.transformation), evidence="Offline heuristic assessment; configure OpenAI for semantic evidence.", issues=[] if score >= 6.5 else ["Could be more explicit."]) for name, score in values.items()}
        return SemanticEvaluation(task_type=task, dimensions=dimensions, strengths=["The requested outcome is identifiable."], recommendations=["State relevant output format and constraints more explicitly."])

    async def improve(self, prompt: str, recommendations: list[str]) -> str:
        suffix = "\n\nPlease return the result in [desired format], respecting [relevant constraints]."
        return prompt if "[desired format]" in prompt else prompt.strip() + suffix
