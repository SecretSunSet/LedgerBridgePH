import logging
from dataclasses import dataclass
from typing import Literal, Protocol

import boto3
import redis
from botocore.config import Config as BotoConfig
from botocore.exceptions import BotoCoreError, ClientError
from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError

from app.core.config import Settings
from app.schemas.health import DependencyCheckResponse

logger = logging.getLogger(__name__)


@dataclass(frozen=True, slots=True)
class DependencyCheck:
    name: str
    ok: bool

    def as_response(self) -> DependencyCheckResponse:
        return DependencyCheckResponse(status="ok" if self.ok else "error")


@dataclass(frozen=True, slots=True)
class ReadinessReport:
    status: Literal["ok", "degraded"]
    checks: dict[str, DependencyCheckResponse]


class HealthProbe(Protocol):
    def check_postgres(self) -> DependencyCheck: ...

    def check_redis(self) -> DependencyCheck: ...

    def check_object_storage(self) -> DependencyCheck: ...


class InfrastructureProbe:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    def check_postgres(self) -> DependencyCheck:
        engine = create_engine(self.settings.database_url, pool_pre_ping=True)

        try:
            with engine.connect() as connection:
                connection.execute(text("SELECT 1"))
            return DependencyCheck(name="postgres", ok=True)
        except SQLAlchemyError:
            logger.warning("PostgreSQL readiness check failed", exc_info=True)
            return DependencyCheck(name="postgres", ok=False)
        finally:
            engine.dispose()

    def check_redis(self) -> DependencyCheck:
        client = redis.from_url(self.settings.redis_url)

        try:
            client.ping()
            return DependencyCheck(name="redis", ok=True)
        except redis.RedisError:
            logger.warning("Redis readiness check failed", exc_info=True)
            return DependencyCheck(name="redis", ok=False)
        finally:
            client.close()

    def check_object_storage(self) -> DependencyCheck:
        client = boto3.client(
            "s3",
            endpoint_url=self.settings.object_storage_endpoint,
            region_name=self.settings.object_storage_region,
            aws_access_key_id=self.settings.object_storage_access_key,
            aws_secret_access_key=self.settings.object_storage_secret_key,
            config=BotoConfig(signature_version="s3v4"),
        )

        try:
            client.head_bucket(Bucket=self.settings.object_storage_bucket)
            return DependencyCheck(name="object_storage", ok=True)
        except (BotoCoreError, ClientError):
            logger.warning("Object storage readiness check failed", exc_info=True)
            return DependencyCheck(name="object_storage", ok=False)


class ReadinessService:
    def __init__(self, probe: HealthProbe) -> None:
        self.probe = probe

    def get_readiness_report(self) -> ReadinessReport:
        checks = [
            self.probe.check_postgres(),
            self.probe.check_redis(),
            self.probe.check_object_storage(),
        ]

        return ReadinessReport(
            status="ok" if all(check.ok for check in checks) else "degraded",
            checks={check.name: check.as_response() for check in checks},
        )


def create_readiness_service(settings: Settings) -> ReadinessService:
    return ReadinessService(probe=InfrastructureProbe(settings))
