import asyncio
from collections.abc import Generator

import pytest
from httpx import ASGITransport, AsyncClient, Response

from app.api.routes.health import get_app_settings, get_readiness_service
from app.core.config import Settings
from app.main import app
from app.schemas.health import DependencyCheckResponse
from app.services.health import ReadinessReport


class StubReadinessService:
    def __init__(self, report: ReadinessReport) -> None:
        self.report = report

    def get_readiness_report(self) -> ReadinessReport:
        return self.report


@pytest.fixture(autouse=True)
def clear_dependency_overrides() -> Generator[None, None, None]:
    app.dependency_overrides.clear()
    yield
    app.dependency_overrides.clear()


async def override_settings() -> Settings:
    return Settings(
        app_name="ledgerbridge-api",
        app_version="0.1.0",
        app_debug=True,
    )


async def get_response(path: str, headers: dict[str, str] | None = None) -> Response:
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://testserver") as client:
        return await client.get(path, headers=headers)


def test_healthz_returns_liveness_payload() -> None:
    app.dependency_overrides[get_app_settings] = override_settings

    response = asyncio.run(
        get_response("/healthz", headers={"x-request-id": "req-health"})
    )

    payload = response.json()

    assert response.status_code == 200
    assert response.headers["x-request-id"] == "req-health"
    assert payload == {
        "status": "ok",
        "service": "ledgerbridge-api",
        "version": "0.1.0",
        "request_id": "req-health",
    }


def test_readyz_returns_ok_when_all_dependencies_are_ready() -> None:
    app.dependency_overrides[get_app_settings] = override_settings

    async def override_readiness_service() -> StubReadinessService:
        return StubReadinessService(
            ReadinessReport(
                status="ok",
                checks={
                    "postgres": DependencyCheckResponse(status="ok"),
                    "redis": DependencyCheckResponse(status="ok"),
                    "object_storage": DependencyCheckResponse(status="ok"),
                },
            )
        )

    app.dependency_overrides[get_readiness_service] = override_readiness_service

    response = asyncio.run(
        get_response("/readyz", headers={"x-request-id": "req-ready"})
    )

    payload = response.json()

    assert response.status_code == 200
    assert payload["status"] == "ok"
    assert payload["request_id"] == "req-ready"
    assert payload["checks"]["postgres"]["status"] == "ok"


def test_readyz_returns_service_unavailable_when_any_dependency_fails() -> None:
    app.dependency_overrides[get_app_settings] = override_settings

    async def override_readiness_service() -> StubReadinessService:
        return StubReadinessService(
            ReadinessReport(
                status="degraded",
                checks={
                    "postgres": DependencyCheckResponse(status="ok"),
                    "redis": DependencyCheckResponse(status="error"),
                    "object_storage": DependencyCheckResponse(status="ok"),
                },
            )
        )

    app.dependency_overrides[get_readiness_service] = override_readiness_service

    response = asyncio.run(get_response("/readyz"))

    payload = response.json()

    assert response.status_code == 503
    assert payload["status"] == "degraded"
    assert payload["checks"]["redis"]["status"] == "error"
