"""This service is responsible for handling Token service""" 
from datetime import datetime, timezone, timedelta

from app.schemas.token import TokenResponse, AccessTokenSchema
from app.core.settings import Settings
from app.exceptions.custom import InvalidCredentialsError, TokenExpiredError

import jwt
import bcrypt

class TokenService():
    """This class maintains  the the token service."""

    def __init__(self, settings: Settings):
        self._settings=settings

    def hash_password(self, password: str) -> str:
        """This function hashes a password using bcrypt."""
        return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        """This function verifies a password against a hashed password using bcrypt."""
        return bcrypt.checkpw(plain_password.encode("utf-8"), hashed_password.encode("utf-8"))

    def _generate_access_token(self, payload:AccessTokenSchema) -> str:
        """Private — called only by generate_tokens."""
        data: dict[str, str | bool | list[str] | datetime] = {
            **payload.model_dump(),
            "type": "access",
            "exp":datetime.now(timezone.utc) + timedelta(minutes=self._settings.access_token_expire_minutes)
        
        }
        return jwt.encode(data, self._settings.jwt_secret_key, self._settings.algorithm)

    def _generate_refresh_token(self, user_id: str)-> str:
        """Private — called only by generate_tokens."""
        data: dict[str, str | datetime]= {
            "user_id": user_id,
            "type": "refresh",
            "exp": datetime.now(timezone.utc) +timedelta(minutes=self._settings.refresh_token_expire_minutes)
        }
        return jwt.encode(data, self._settings.refresh_secret_key, self._settings.algorithm)

    def generate_tokens(self, payload: AccessTokenSchema) -> TokenResponse:
        """Public — call this everywhere (signup, login, refresh)."""
        return TokenResponse(
            access_token=self._generate_access_token(payload=payload),
            refresh_token=self._generate_refresh_token(user_id=payload.user_id),
        )

    def verify_access_token(self, token: str) -> AccessTokenSchema:
        """This token verify the tokens"""
        try:
            payload=jwt.decode(token, self._settings.jwt_secret_key, algorithms=[self._settings.algorithm])
            if payload.get("type") != "access":
                raise InvalidCredentialsError("Invalid Token")
            return AccessTokenSchema(**payload)
        except jwt.ExpiredSignatureError as exc:
            raise TokenExpiredError() from exc
        except jwt.InvalidTokenError as exc:
            raise InvalidCredentialsError() from exc

    def verify_refresh_token(self, token: str) -> str:
        """This token verify the tokens"""
        try:
            payload =jwt.decode(token, self._settings.refresh_secret_key, algorithms=[self._settings.algorithm])
            if payload.get("type") != "refresh":
                raise InvalidCredentialsError("Invalid Token")
            return payload["user_id"]
        except jwt.ExpiredSignatureError as exc:
            raise TokenExpiredError() from exc
        except jwt.InvalidTokenError as exc:
            raise InvalidCredentialsError() from exc
