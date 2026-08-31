from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from typing import Any, List

from app.schemas.token import AccessTokenSchema
from app.core.settings import Settings
from app.services.token_service import TokenService
from app.exceptions.custom import EmailIsNotVerified
from app.dependencies.settings import get_settings
from app.exceptions.custom import TokenExpiredError, InvalidCredentialsError
security = HTTPBearer(auto_error=True)

def get_token_service(settings: Settings = Depends(get_settings)) -> TokenService:
    """Returns token service DI"""
    return TokenService(settings=settings)

class CurrentUser:
    """
    → only decodes the token, NO email_verified check
    → use on: otp-generate, otp-verify
    """
    async def __call__(
        self,
        credentials: HTTPAuthorizationCredentials = Depends(security),
        token_service: TokenService = Depends(get_token_service),
    ) -> AccessTokenSchema:
        try:
            return token_service.verify_access_token(credentials.credentials)
        except TokenExpiredError:
            raise HTTPException(status_code=401, detail="Token has expired", headers={"WWW-Authenticate": "Bearer"})
        except InvalidCredentialsError:
            raise HTTPException(status_code=401, detail="Could not validate credentials", headers={"WWW-Authenticate": "Bearer"})

class VerifiedUser:
    """
    → decodes token + checks email_verified == True
    → use on: private-endpoint, private-endpoint-role
    """
    async def __call__(
        self,
        current_user:AccessTokenSchema = Depends(CurrentUser())
        ) -> AccessTokenSchema:
            if current_user.email_verified is False:
                raise EmailIsNotVerified()
            return current_user

class RequireRole:
    """Checks that the user has at least one of the allowed roles."""

    def __init__(self, allowed_roles: List[str]) -> None:
        self._allowed_roles=allowed_roles

    def __call__(
        self,
        current_user: AccessTokenSchema = Depends(VerifiedUser())
        ) -> Any:
        if not any(role in current_user.roles for role in self._allowed_roles):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Insufficient permissions",
            )
        return current_user