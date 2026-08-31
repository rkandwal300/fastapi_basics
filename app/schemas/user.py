"""The pydantic schema for the user model."""
import re
from enum import Enum
from datetime import datetime, timezone
from typing import Annotated, List, Optional
from pydantic import BaseModel, ConfigDict, Field, EmailStr, field_validator
from app.database.roles import Roles

class AuthProvider(str, Enum):
    """Enumeration of supported authentication providers."""
    GOOGLE = "google"
    LOCAL = "local"

class AuthProviderSchema(BaseModel):
    """Embedded document for a linked auth provider."""
    model_config = ConfigDict(extra="ignore")
    provider: AuthProvider
    provider_user_id: Optional[str] = None
    linked_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class PasswordMixin(BaseModel):
    """Reusable password field with validation."""
    password: Annotated[str, Field(..., description="The password of the user.")]

    @field_validator("password")
    @classmethod
    def validate_password(cls, value: str) -> str:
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

class LoginPayload(PasswordMixin):
    """Schema used for login"""
    model_config=ConfigDict(extra="ignore")
    email: Annotated[EmailStr, Field(..., description="The email address of the user.")]

class UserBaseSchema(BaseModel):
    """Shared fields across all user schemas."""
    model_config = ConfigDict(extra="allow")
    full_name: Annotated[str, Field(..., min_length=5, description="The full name of the user.")]
    email: Annotated[EmailStr, Field(..., description="The email address of the user.")]

class CreateUserPayload(UserBaseSchema, PasswordMixin):
    """Request body for user signup."""
    model_config = ConfigDict(extra="ignore")
class CreateUserSchema(UserBaseSchema):
    """Internal schema for writing a user document to the DB."""
    hashed_password: Annotated[str, Field(..., description="Bcrypt hash of the user's password.")]
    email_verified: bool = False
    is_active: bool = True
    roles: List[str] = Field(default_factory=lambda: [Roles.USER])
    auth_providers: List[AuthProviderSchema] = Field(default_factory=lambda: [])
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    last_login_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class UserSchema(UserBaseSchema):
    """API response shape for a user — never exposes hashed_password."""
    model_config = ConfigDict(extra="ignore", populate_by_name=True)
    id: Annotated[str, Field(..., alias="_id")]
    email_verified: bool
    is_active: bool
    roles: List[str]
    auth_providers: List[AuthProviderSchema]
    created_at: datetime
    updated_at: datetime
    last_login_at: Optional[datetime] = None

class UserDocument(UserBaseSchema):
    """Internal DB read schema — includes hashed_password. Never expose via API."""
    model_config = ConfigDict(extra="ignore", populate_by_name=True)
    id: Annotated[str, Field(..., alias="_id")]
    hashed_password: str
    email_verified: bool
    is_active: bool
    roles: List[str]

class UpdateUserSchema(UserBaseSchema):
    """Partial update — all fields optional."""
    model_config = ConfigDict(extra="ignore") 
    email_verified: Optional[bool] = None
    roles: Optional[List[str]] = None
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
