from fastapi import APIRouter

api_router = APIRouter()

@api_router.get("/health", tags=["health"])
def api_health():
    return {"status": "ok", "version": "v1"}
