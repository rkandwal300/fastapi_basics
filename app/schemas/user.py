"""The pydantic schema for the user model."""
import re
from enum import Enum
from datetime import datetime, timezone
from typing import Annotated, List, Optional
from pydantic import BaseModel, ConfigDict, Field, EmailStr, field_validator

class AuthProvider(str,Enum):
    GOOGLE = "google"
    LOCAL = "local"

class CreateUserPayload(BaseModel):
    """The pydantic payload for the signin user api."""
    model_config = ConfigDict(extra="ignore")
    full_name: Annotated[str, Field(..., description="The name of the user.", min_length=5, )]
    email: Annotated[EmailStr, Field(..., description="The email address of the user.", min_length=5)]
    password: Annotated[str, Field(..., description="The password of the user.")]

    @field_validator("password")
    @classmethod
    def validate_password(cls, value: str) -> str:
        """Validate the password field."""
        if not value:
            raise ValueError("Password is required.")
        if len(value) < 6 or len(value) > 30:
            raise ValueError("Password must be between 6 and 30 characters.")
        if re.search(r"\s", value):
            raise ValueError("Password must not contain spaces.")
        if not re.search(r"[a-z]", value):
            raise ValueError("Password must contain at least one lowercase letter.")
        if not re.search(r"[A-Z]", value):
            raise ValueError("Password must contain at least one uppercase letter.")
        if not re.search(r"\d", value):
            raise ValueError("Password must contain at least one digit.")
        if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", value):
            raise ValueError("Password must contain at least one special character.")
        return value

class AuthProviderSchema(BaseModel):
    """The pydantic schema for the auth providers model."""
    model_config = ConfigDict(extra="ignore")
    
    provider: Annotated[str, Field(..., description="The name of the auth provider.")]
    provider_user_id: Annotated[Optional[str], Field( default=None, description="The unique identifier of the user in the auth provider.",)]
    linked_at:datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class CreateUserSchema(BaseModel):
    """The pydantic schema for the create user model.""" 
    model_config = ConfigDict(extra="ignore")
    
    email: Annotated[EmailStr, Field(..., description="The email address of the user.")]
    email_verified: Annotated[bool, Field(..., description="Whether the user's email address has been verified.")]
    full_name: Annotated[str, Field(..., description="The full name of the user.")]
    hashed_password: Annotated[str, Field(..., description="The hashed password of the user.")]
    is_active: Annotated[bool, Field(..., description="Whether the user is active.")]
    roles: Annotated[List[str], Field(..., description="The roles assigned to the user.")]
    auth_providers: Annotated[List[AuthProviderSchema], Field(..., description="The authentication providers linked to the user.")]
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class UserSchema(BaseModel):
    """The pydantic schema for the user model.""" 
    model_config = ConfigDict(extra="ignore")
    id: Annotated[str, Field(..., alias="_id", description="The unique identifier of the user.")]
    email: Annotated[EmailStr, Field(..., description="The email address of the user.")]
    email_verified: Annotated[bool, Field(..., description="Whether the user's email address has been verified.")]
    full_name: Annotated[str, Field(..., description="The full name of the user.")]
    hashed_password: Annotated[str, Field(..., description="The hashed password of the user.")]
    is_active: Annotated[bool, Field(..., description="Whether the user is active.")]
    roles: Annotated[List[str], Field(..., description="The roles assigned to the user.")]
    auth_providers: Annotated[List[AuthProviderSchema], Field(..., description="The authentication providers linked to the user.")]
    created_at: Annotated[datetime, Field(..., description="The date and time when the user was created.")]
    updated_at: Annotated[datetime, Field(..., description="The date and time when the user was last updated.")]
    last_login_at: Annotated[datetime, Field(..., description="The date and time when the user last logged in.")]

class UpdateUserSchema(BaseModel):
    """Partial update schema — all fields optional except updated_at."""
    model_config = ConfigDict(extra="ignore")
    email: Optional[EmailStr] = None
    email_verified: Optional[bool] = None
    full_name: Optional[str] = None
    hashed_password: Optional[str] = None
    is_active: Optional[bool] = None
    last_login_at: Optional[datetime] = None
    roles: Optional[List[str]] = None
    auth_providers: Optional[List[AuthProviderSchema]] = None
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
