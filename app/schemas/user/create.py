"""The pydantic schema for the create user model."""
from typing import Annotated
from pydantic import BaseModel, Field, EmailStr

class CreateUserSchema(BaseModel):
    """The pydantic schema for the create user model."""
    full_name: Annotated[str, Field(..., description="The name of the user.")]
    email: Annotated[EmailStr, Field(..., description="The email address of the user.")]
    password: Annotated[str, Field(..., description="The password of the user.")]
