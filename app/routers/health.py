"""Health check endpoints for app and MongoDB status."""
from fastapi import APIRouter
from database.connection import MongoManager 
from app.schemas.response import AppResponse

router = APIRouter(prefix="/health", tags=["Health"])

@router.get("/")
async def health_check() ->AppResponse [dict]:
    """Returns overall app and MongoDB health status."""
    mongo_connected = await MongoManager.is_mongodb_connected()
    return AppResponse(
        status="pass",
        message="Health check completed successfully.",
        data={ 
            "mongodb": "connected" if mongo_connected else "disconnected",
        }
    )