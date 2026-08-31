"""This module contains the UserRepository class, which provides methods to interact with the users collection in the database."""
from typing import Any
from bson import ObjectId
from motor.motor_asyncio import AsyncIOMotorDatabase
from pymongo.errors import DuplicateKeyError
from app.database.collections import Collections
from app.schemas.user import CreateUserSchema, UserSchema, UserDocument
from app.exceptions.custom import UserAlreadyExistsError
class UserRepository:
    """This class provides methods to interact with the users collection in the database."""
    def __init__(self, db: AsyncIOMotorDatabase[Any]):
        self.collection = db[Collections.USERS]

    async def find_user_by_email(self, email: str) -> UserSchema | None:
        """This method finds a user by their email address."""
        doc = await self.collection.find_one({"email": email})
        if doc is None:
            return None
        doc["_id"] = str(doc["_id"])
        return UserSchema(**doc)

    async def find_user_by_email_with_password(self, email: str) -> UserDocument | None:
        """This method finds a user by their email address."""
        doc = await self.collection.find_one({"email": email})
        if doc is None:
            return None
        doc["_id"] = str(doc["_id"])
        return UserDocument(**doc)

    async def find_user_by_id(self, id: str) -> UserSchema | None:
        """This method finds a user by their email address."""
        doc = await self.collection.find_one({"_id": ObjectId(id)})
        if doc is None:
            return None
        doc["_id"] = str(doc["_id"])
        return UserSchema(**doc)

    async def create_user(self, user_doc: CreateUserSchema) -> UserSchema :
        """This method creates a new user in the database."""
        user_dict = user_doc.model_dump()
        try:
            result =  await self.collection.insert_one(user_dict) 
            user_dict["_id"] = str(result.inserted_id)

            return UserSchema(**user_dict)
        except DuplicateKeyError as exc:
            raise UserAlreadyExistsError(exc) from exc
