from fastapi import APIRouter

from app.api.routes.health import router as health_router
from app.api.routes.memberships import router as memberships_router
from app.api.routes.session import router as session_router

api_router = APIRouter()
api_router.include_router(health_router)
api_router.include_router(session_router)
api_router.include_router(memberships_router)
