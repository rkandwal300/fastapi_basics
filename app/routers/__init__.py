"""API routers package — collects all sub-routers under /api prefix."""
from fastapi import APIRouter
from app.routers.health import router as health_router

api_router = APIRouter(prefix="/api")
api_router.include_router(health_router)
