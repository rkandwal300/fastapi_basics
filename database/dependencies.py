"""  "This modules return database fore dependency Injection"""
from typing import Any
from motor.motor_asyncio import AsyncIOMotorDatabase
from database.connection import MongoManager

def get_db() -> AsyncIOMotorDatabase[Any]:
    "This methods return database fore dependency Injection"
    db = MongoManager.get_database()
    return db
