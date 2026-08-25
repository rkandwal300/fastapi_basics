from typing import List, Optional
from datetime import datetime, timezone
from pydantic import BaseModel, Field, EmailStr
from app.schemas.user.read import AuthProviders

class UpdateUserSchema(BaseModel):
    """Partial update schema — all fields optional except updated_at."""
    email: Optional[EmailStr] = None
    email_verified: Optional[bool] = None
    full_name: Optional[str] = None
    hashed_password: Optional[str] = None
    is_active: Optional[bool] = None
    last_login_at: Optional[datetime] = None
    roles: Optional[List[str]] = None
    auth_providers: Optional[List[AuthProviders]] = None
    # new field
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
