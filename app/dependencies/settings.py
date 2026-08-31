"""  "This modules return database fore dependency Injection"""
from typing import Any
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.database.connection import MongoManager
from app.core.settings import Settings, settings

def get_db() -> AsyncIOMotorDatabase[Any]:
    "This methods return database fore dependency Injection"
    db = MongoManager.get_database()
    return db

def get_settings() -> Settings:
    """This method returns the settings object"""
    return settings