from fastapi import APIRouter

from app.modules.analytics.router import router as analytics_router

api_router = APIRouter()

api_router.include_router(analytics_router)


@api_router.get("/health", tags=["health"])
def api_health():
    return {"status": "ok", "version": "v1"}