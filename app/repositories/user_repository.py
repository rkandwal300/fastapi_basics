"""This module contains the UserRepository class, which provides methods to interact with the users collection in the database."""
from typing import Any
from motor.motor_asyncio import AsyncIOMotorDatabase
from pymongo.errors import DuplicateKeyError
from database.collections import Collections
from app.schemas.user import CreateUserSchema
from app.exceptions.custom import UserAlreadyExistsError

class UserRepository:
    """This class provides methods to interact with the users collection in the database."""
    def __init__(self, db: AsyncIOMotorDatabase[Any]):
        self.collection = db[Collections.USERS]

    async def find_user_by_email(self, email: str) -> dict[str, Any] | None:
        """This method finds a user by their email address."""
        return await self.collection.find_one({"email": email})

    async def create_user(self, user_doc: CreateUserSchema) -> dict[str, Any]:
        """This method creates a new user in the database."""
        user_dict = user_doc.model_dump()
        try:
            await self.collection.insert_one(user_dict)
        except DuplicateKeyError:
            raise UserAlreadyExistsError()
        return {
            "email": user_dict["email"],
            "full_name": user_dict["full_name"],
            "email_verified": user_dict["email_verified"],
        }