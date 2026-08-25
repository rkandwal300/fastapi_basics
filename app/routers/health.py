"""Health check endpoints for app and MongoDB status."""
from fastapi import APIRouter
from database.connection import MongoManager 


router = APIRouter(prefix="/health", tags=["Health"])

@router.get("/")
async def health_check():
    """Returns overall app and MongoDB health status."""
    mongo_connected = await MongoManager.is_mongodb_connected()
    return {
        "app": "healthy",
        "mongodb": "connected" if mongo_connected else "disconnected",
    }