from typing import Annotated

from fastapi import APIRouter, Depends, Request, Response, status
from fastapi.responses import JSONResponse

from app.api.http import get_request_id
from app.core.config import Settings, get_settings
from app.schemas.health import HealthzResponse, ReadyzResponse
from app.services.health import ReadinessService, create_readiness_service

router = APIRouter(tags=["Health"])


async def get_app_settings() -> Settings:
    return get_settings()


SettingsDependency = Annotated[Settings, Depends(get_app_settings)]


async def get_readiness_service(
    settings: SettingsDependency,
) -> ReadinessService:
    return create_readiness_service(settings)


ReadinessServiceDependency = Annotated[ReadinessService, Depends(get_readiness_service)]


@router.get("/healthz", response_model=HealthzResponse)
async def get_healthz(
    request: Request,
    response: Response,
    settings: SettingsDependency,
) -> HealthzResponse:
    request_id = get_request_id(request)
    response.headers["x-request-id"] = request_id
    return HealthzResponse(
        status="ok",
        service=settings.app_name,
        version=settings.app_version,
        request_id=request_id,
    )


@router.get(
    "/readyz",
    response_model=ReadyzResponse,
    responses={status.HTTP_503_SERVICE_UNAVAILABLE: {"model": ReadyzResponse}},
)
async def get_readyz(
    request: Request,
    response: Response,
    settings: SettingsDependency,
    readiness_service: ReadinessServiceDependency,
) -> ReadyzResponse | JSONResponse:
    report = readiness_service.get_readiness_report()
    request_id = get_request_id(request)
    payload = ReadyzResponse(
        status=report.status,
        service=settings.app_name,
        version=settings.app_version,
        request_id=request_id,
        checks=report.checks,
    )

    if report.status == "degraded":
        error_response = JSONResponse(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            content=payload.model_dump(),
        )
        error_response.headers["x-request-id"] = request_id
        return error_response

    response.headers["x-request-id"] = request_id

    return payload
