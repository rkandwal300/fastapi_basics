"""The pydantic schema for the auth providers model."""
from typing import Annotated, List
from datetime import datetime
from bson import ObjectId
from pydantic import BaseModel, Field, EmailStr


class AuthProviders(BaseModel):
    """The pydantic schema for the auth providers model."""
    provider: Annotated[str, Field(..., description="The name of the auth provider.")]
    provider_user_id: Annotated[str| None, Field(..., description="The unique identifier of the user in the auth provider.")]
    linked_at: Annotated[datetime, Field(..., description="The date and time when the user linked their account with the auth provider.")]

class UserSchema(BaseModel):
    """The pydantic schema for the user model.""" 
    id: Annotated[ObjectId, Field(..., alias="_id", description="The unique identifier of the user.")]
    email: Annotated[EmailStr, Field(..., description="The email address of the user.")]
    email_verified: Annotated[bool, Field(..., description="Whether the user's email address has been verified.")]
    full_name: Annotated[str, Field(..., description="The full name of the user.")]
    hashed_password: Annotated[str, Field(..., description="The hashed password of the user.")]
    is_active: Annotated[bool, Field(..., description="Whether the user is active.")]
    roles: Annotated[List[str], Field(..., description="The roles assigned to the user.")]
    auth_providers: Annotated[List[AuthProviders], Field(..., description="The authentication providers linked to the user.")]
    created_at: Annotated[datetime, Field(..., description="The date and time when the user was created.")]
    updated_at: Annotated[datetime, Field(..., description="The date and time when the user was last updated.")]
    last_login_at: Annotated[datetime, Field(..., description="The date and time when the user last logged in.")]
