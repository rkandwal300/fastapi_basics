"""This module contains user-related business logic."""
from typing import Any
from motor.motor_asyncio import AsyncIOMotorDatabase
import bcrypt
from core.settings import Settings
from app.schemas.user import CreateUserPayload, CreateUserSchema, AuthProvider, AuthProviderSchema
from app.repositories.user_repository import UserRepository
from app.exceptions.custom import UserAlreadyExistsError
from database.roles import Roles

def _hash_password(password: str) -> str:
    """This function hashes a password using bcrypt."""
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

def _verify_password(plain_password: str, hashed_password: str) -> bool:
    """This function verifies a password against a hashed password using bcrypt."""
    return bcrypt.checkpw(plain_password.encode("utf-8"), hashed_password.encode("utf-8"))

class UserService():
    """This class provides methods to handle user-related business logic, such as creating a new user."""
    def __init__(self, db: AsyncIOMotorDatabase[Any], settings: Settings):
        self.db = db
        self.settings = settings
        self.repository = UserRepository(db=db)

    async def create_user(self, user_data: CreateUserPayload) -> Any:
        """This method creates a new user in the database."""
        is_user_exists = await self.repository.find_user_by_email(email=user_data.email)

        if is_user_exists:
            raise UserAlreadyExistsError()

        user_doc  = CreateUserSchema(
            email=user_data.email,
            email_verified=False,
            full_name=user_data.full_name,
            hashed_password=_hash_password(user_data.password),
            is_active=True,
            roles=[Roles.USER.value],
            auth_providers=[AuthProviderSchema(
                provider=AuthProvider.LOCAL.value,
                provider_user_id=None,
            )],
        )

        return await self.repository.create_user(user_doc=user_doc )
