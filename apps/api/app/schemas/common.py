from datetime import datetime

from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel


class ApiSchema(BaseModel):
    model_config = ConfigDict(
        alias_generator=to_camel,
        populate_by_name=True,
        use_enum_values=True,
        extra="forbid",
    )


class MetaResponse(ApiSchema):
    request_id: str
    timestamp: datetime


class ErrorPayloadResponse(ApiSchema):
    code: str
    message: str
    details: dict[str, object] | None = None


class ErrorEnvelope(ApiSchema):
    error: ErrorPayloadResponse
    meta: MetaResponse
