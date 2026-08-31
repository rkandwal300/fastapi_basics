from typing import Any
from fastapi import Depends
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.core.settings import Settings
from app.services.user_service import UserService 
from app.dependencies.settings import get_db, get_settings

 
def get_user_service(db: AsyncIOMotorDatabase[Any] = Depends(get_db), settings: Settings = Depends(get_settings)) -> UserService:
    """Dependency function to provide an instance of UserService."""
    return UserService(db=db, settings=settings)