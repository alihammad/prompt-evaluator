# Prompt Evaluator

An evidence-first FastAPI MVP for evaluating the quality of a prompt. An LLM classifies the task and evaluates eight independent dimensions; application code, never the LLM, computes the final score.

## Architecture

`Prompt → LLMProvider semantic evaluation → Pydantic validation → DeterministicScorer → API response`

The provider interface isolates model vendors. `MockProvider` is the default for runnable local development. It is deliberately heuristic and clearly identifies its evidence as offline; use `LLM_PROVIDER=openai` for semantic evaluation.

## Run

Requires Python 3.11+.

```bash
python -m venv .venv
. .venv/bin/activate
pip install -e '.[dev]'
cp .env.example .env
uvicorn app.main:app --reload
```

Open [Swagger UI](http://127.0.0.1:8000/docs), or call:

```bash
curl -X POST http://127.0.0.1:8000/evaluate \
  -H 'content-type: application/json' \
  -d '{"prompt":"Write Python code that reads a CSV and loads it into BigQuery."}'
```

To use OpenAI, set `LLM_PROVIDER=openai` and `OPENAI_API_KEY` in `.env`. No credentials are logged or returned. User prompt logging is disabled by default.

The optional React frontend can be run in another terminal:

```bash
cd frontend
npm install
npm run dev
```

## Scoring

The default weights are clarity 20%, context 15%, specificity 15%, intent 15%, constraints 10%, output specification 15%, examples 5%, and robustness 5%. Task-specific weights live in `app/rubrics/default.py` and are validated to total 1.0. Dimensions are 0–10 and the weighted sum is rounded to one decimal. Grade thresholds are configurable in the same module.

Dimensions that are irrelevant to a task are still semantically recorded as `relevant: false`; their evaluator score should not be lowered merely for absence. Future calibration can adapt this policy without coupling it to the API or provider.

Confidence is a deterministic 0–1 heuristic based on field completeness, ambiguities, missing information, and reported issues. It is not a claim of objective scoring precision.

## API

- `GET /health` — service/provider status
- `POST /evaluate` — validated evaluation, score, grade and recommendations
- `POST /improve` — an independent improvement pass that does not alter scoring
- `GET /rubrics` and `GET /config` — active evaluation configuration (no secrets)

## Tests and limitations

```bash
pytest
ruff check .
```

Unit and integration tests use the offline provider; a real-provider integration test can be added in CI after credentials are available. The MVP has no authentication, persistence, rate limiter, ensemble, or browser frontend. For production, add provider retry/backoff, structured telemetry, authentication, and calibrated human-labeled datasets.
