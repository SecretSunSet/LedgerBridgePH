from typing import Literal

from pydantic import BaseModel


class DependencyCheckResponse(BaseModel):
    status: Literal["ok", "error"]


class HealthzResponse(BaseModel):
    status: Literal["ok"]
    service: str
    version: str
    request_id: str


class ReadyzResponse(BaseModel):
    status: Literal["ok", "degraded"]
    service: str
    version: str
    request_id: str
    checks: dict[str, DependencyCheckResponse]
