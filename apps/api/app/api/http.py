from datetime import UTC, datetime
from typing import cast
from uuid import uuid4

from fastapi import Request

from app.schemas.common import MetaResponse


def get_request_id(request: Request) -> str:
    request_id = cast(str | None, getattr(request.state, "request_id", None))
    if request_id is not None:
        return request_id

    request_id = request.headers.get("x-request-id", str(uuid4()))
    request.state.request_id = request_id
    return request_id


def build_meta(request_id: str) -> MetaResponse:
    return MetaResponse(
        request_id=request_id,
        timestamp=datetime.now(UTC),
    )
