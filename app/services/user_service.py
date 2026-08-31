"""This module contains user-related business logic."""
from typing import Any
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.core.settings import Settings
from app.repositories.user_repository import UserRepository
from app.exceptions.custom import UserAlreadyExistsError, UserDoesNotExistsError, InvalidCredentialsError
from app.database.roles import Roles

from app.services.token_service import TokenService

from app.schemas.token import TokenResponse, AccessTokenSchema, RefreshTokenPayload
from app.schemas.user import CreateUserPayload, CreateUserSchema, AuthProvider, AuthProviderSchema, LoginPayload


class UserService():
    """This class provides methods to handle user-related business logic"""

    def __init__(self, db: AsyncIOMotorDatabase[Any], settings: Settings):
        self._db = db
        self._settings = settings
        self._repository = UserRepository(db=db)
        self._token = TokenService(settings=settings)

    async def create_user(self, user_data: CreateUserPayload) -> TokenResponse:
        """This method creates a new user in the database."""
        is_user_exists = await self._repository.find_user_by_email(email=user_data.email)

        if is_user_exists:
            raise UserAlreadyExistsError()

        user_doc  = CreateUserSchema(
            email=user_data.email,
            full_name=user_data.full_name,
            hashed_password=self._token.hash_password(user_data.password),
            roles=[Roles.USER],
            auth_providers=[AuthProviderSchema(
                provider=AuthProvider.LOCAL,
                provider_user_id=None,
            )],
        )
        user_response = await self._repository.create_user(user_doc=user_doc)
        tokens = self._token.generate_tokens(AccessTokenSchema(
            user_id=user_response.id,
            email_verified=user_response.email_verified,
            roles=user_response.roles
        ) )
        return tokens

    async def login(self, payload: LoginPayload) -> TokenResponse:
        """This service use for login authentication."""
        user_doc = await self._repository.find_user_by_email_with_password(email=str(payload.email))
        if user_doc is None:
            raise UserDoesNotExistsError()

        is_password_matched = self._token.verify_password(
            plain_password=payload.password,
            hashed_password=user_doc.hashed_password
        )
        if not is_password_matched:
            raise InvalidCredentialsError()

        return self._token.generate_tokens(AccessTokenSchema(
            user_id=user_doc.id,
            email_verified=user_doc.email_verified,
            roles=user_doc.roles
        ))

    
    async def generate_new_tokens(self, payload:RefreshTokenPayload) -> TokenResponse:
        """This method is used for re generating tokens"""
        user_id= self._token.verify_refresh_token(payload.refresh_token)
        user_doc=  await self._repository.find_user_by_id(user_id)
        if user_doc is None:
            raise UserDoesNotExistsError()
        tokens = self._token.generate_tokens(AccessTokenSchema(
            user_id=user_doc.id,
            email_verified=user_doc.email_verified,
            roles=user_doc.roles
        ) )
        return tokens
