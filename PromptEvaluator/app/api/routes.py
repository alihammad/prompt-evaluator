import logging
import time
import uuid

from fastapi import APIRouter, HTTPException, Request

from app.config.settings import Settings
from app.llm.base import LLMProviderError
from app.models.evaluation import TaskType
from app.models.requests import EvaluateRequest, ImproveRequest
from app.models.responses import EvaluateResponse, ImproveResponse
from app.rubrics.default import RUBRICS, weights_for

logger = logging.getLogger(__name__)
router = APIRouter()


def _validate_size(prompt: str, settings: Settings) -> None:
    if len(prompt) > settings.max_prompt_chars:
        raise HTTPException(413, f"Prompt exceeds configured limit of {settings.max_prompt_chars} characters.")


@router.get("/health")
async def health(request: Request):
    settings: Settings = request.app.state.settings
    return {"status": "ok", "provider": settings.llm_provider, "model": settings.llm_model}


@router.post("/evaluate", response_model=EvaluateResponse)
async def evaluate(body: EvaluateRequest, request: Request):
    settings: Settings = request.app.state.settings
    _validate_size(body.prompt, settings)
    request_id, started = str(uuid.uuid4()), time.perf_counter()
    try:
        result = await request.app.state.evaluator.evaluate(body.prompt)
    except LLMProviderError as exc:
        logger.warning("evaluation_failed request_id=%s error=%s", request_id, exc)
        raise HTTPException(502, "The evaluator provider could not complete the request.") from exc
    logger.info("evaluation request_id=%s task_type=%s model=%s latency_ms=%d", request_id, result.task_type.value, settings.llm_model, (time.perf_counter() - started) * 1000)
    return result


@router.post("/improve", response_model=ImproveResponse)
async def improve(body: ImproveRequest, request: Request):
    _validate_size(body.prompt, request.app.state.settings)
    try:
        prompt, changes = await request.app.state.improver.improve(body.prompt)
        return ImproveResponse(improved_prompt=prompt, changes=changes)
    except LLMProviderError as exc:
        raise HTTPException(502, "The improvement provider could not complete the request.") from exc


@router.get("/rubrics")
async def rubrics():
    return {name.value: rubric for name, rubric in RUBRICS.items()}


@router.get("/config")
async def config(request: Request):
    settings: Settings = request.app.state.settings
    return {"provider": settings.llm_provider, "model": settings.llm_model, "max_prompt_chars": settings.max_prompt_chars,
            "weights": {task.value: {name.value: weight for name, weight in weights_for(task).items()} for task in TaskType}}
