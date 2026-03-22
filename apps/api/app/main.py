from collections.abc import Awaitable, Callable
from uuid import uuid4

from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.api.http import build_meta, get_request_id
from app.api.router import api_router
from app.core.config import get_settings
from app.core.errors import ApiError
from app.core.logging import configure_logging
from app.core.request_id import reset_request_id, set_request_id
from app.schemas.common import ErrorEnvelope, ErrorPayloadResponse


def create_application() -> FastAPI:
    settings = get_settings()
    configure_logging(settings.log_level)

    application = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        debug=settings.app_debug,
    )
    application.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
        expose_headers=["x-request-id"],
    )

    @application.middleware("http")
    async def request_id_middleware(
        request: Request,
        call_next: Callable[[Request], Awaitable[Response]],
    ) -> Response:
        request_id = request.headers.get("x-request-id", str(uuid4()))
        request.state.request_id = request_id
        token = set_request_id(request_id)

        try:
            response = await call_next(request)
        finally:
            reset_request_id(token)

        response.headers["x-request-id"] = request_id
        return response

    @application.exception_handler(ApiError)
    async def api_error_handler(request: Request, exc: ApiError) -> JSONResponse:
        payload = ErrorEnvelope(
            error=ErrorPayloadResponse(
                code=exc.code,
                message=exc.message,
                details=dict(exc.details) if exc.details is not None else None,
            ),
            meta=build_meta(get_request_id(request)),
        )
        return JSONResponse(
            status_code=exc.status_code,
            content=payload.model_dump(by_alias=True, mode="json"),
            headers=dict(exc.headers) if exc.headers is not None else None,
        )

    application.include_router(api_router)

    return application


app = create_application()
