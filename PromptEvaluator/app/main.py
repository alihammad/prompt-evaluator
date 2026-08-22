import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import router
from app.config.settings import get_settings
from app.llm.mock_provider import MockProvider
from app.llm.openai_provider import OpenAIProvider
from app.services.evaluator import EvaluatorService
from app.services.improver import ImproverService


def create_app() -> FastAPI:
    settings = get_settings()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s %(message)s")
    if settings.llm_provider == "mock":
        provider = MockProvider()
    elif settings.llm_provider == "openai":
        provider = OpenAIProvider(settings)
    else:
        raise RuntimeError("LLM_PROVIDER must be 'mock' or 'openai'.")
    evaluator = EvaluatorService(provider)
    app = FastAPI(title="Prompt Evaluator", version="0.1.0")
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
        allow_origin_regex=r"https?://(localhost|127\.0\.0\.1|192\.168\.\d+\.\d+):\d+",
        allow_methods=["GET", "POST"],
        allow_headers=["content-type"],
    )
    app.state.settings = settings
    app.state.evaluator = evaluator
    app.state.improver = ImproverService(provider, evaluator)
    app.include_router(router)
    return app


app = create_app()
