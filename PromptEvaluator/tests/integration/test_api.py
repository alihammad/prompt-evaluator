import httpx
import pytest

from app.main import create_app


@pytest.fixture
def anyio_backend():
    return "asyncio"


@pytest.mark.anyio
async def test_health_and_offline_evaluation():
    transport = httpx.ASGITransport(app=create_app())
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        assert (await client.get("/health")).json()["status"] == "ok"
        response = await client.post("/evaluate", json={"prompt": "Write Python code that reads a CSV and loads it into BigQuery."})
        assert response.status_code == 200
        data = response.json()
        assert 0 <= data["overall_score"] <= 10
        assert len(data["dimensions"]) == 8
