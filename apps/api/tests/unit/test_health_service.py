from app.schemas.health import DependencyCheckResponse
from app.services.health import DependencyCheck, ReadinessService


class StubProbe:
    def __init__(
        self,
        postgres_ok: bool,
        redis_ok: bool,
        object_storage_ok: bool,
    ) -> None:
        self.postgres_ok = postgres_ok
        self.redis_ok = redis_ok
        self.object_storage_ok = object_storage_ok

    def check_postgres(self) -> DependencyCheck:
        return DependencyCheck(name="postgres", ok=self.postgres_ok)

    def check_redis(self) -> DependencyCheck:
        return DependencyCheck(name="redis", ok=self.redis_ok)

    def check_object_storage(self) -> DependencyCheck:
        return DependencyCheck(name="object_storage", ok=self.object_storage_ok)


def test_readiness_service_reports_ok_when_all_dependencies_pass() -> None:
    service = ReadinessService(
        probe=StubProbe(postgres_ok=True, redis_ok=True, object_storage_ok=True)
    )

    report = service.get_readiness_report()

    assert report.status == "ok"
    assert report.checks["postgres"] == DependencyCheckResponse(status="ok")
    assert report.checks["redis"] == DependencyCheckResponse(status="ok")
    assert report.checks["object_storage"] == DependencyCheckResponse(status="ok")


def test_readiness_service_reports_degraded_when_any_dependency_fails() -> None:
    service = ReadinessService(
        probe=StubProbe(postgres_ok=True, redis_ok=False, object_storage_ok=True)
    )

    report = service.get_readiness_report()

    assert report.status == "degraded"
    assert report.checks["redis"] == DependencyCheckResponse(status="error")
