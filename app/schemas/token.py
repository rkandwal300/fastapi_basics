from pydantic import BaseModel, ConfigDict, Field

class TokenResponse(BaseModel):
    """Schema of tokens"""
    access_token: str
    refresh_token: str
    token_type: str = "bearer"

class AccessTokenSchema(BaseModel):
    """Payload schema for generating accessToken"""
    model_config=ConfigDict(extra="ignore", populate_by_name=True)
    user_id:str
    email_verified:bool
    roles:list[str]

class RefreshTokenPayload(BaseModel):
    """Api Payload for refresh token api"""
    model_config=ConfigDict(extra="ignore", populate_by_name=True)
    refresh_token:str = Field(..., alias="refresh_token")