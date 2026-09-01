from pydantic import BaseModel, Field, ConfigDict, EmailStr
from typing import Annotated
from app.database.collections import OtpPurposeCollections
from datetime import datetime, timedelta, timezone 

class OtpBaseSchema(BaseModel):
    model_config = ConfigDict(extra="forbid")
    
    email: Annotated[EmailStr, Field(description="The email address associated with the OTP.")]
    otp_hash: Annotated[str, Field(description="The hashed OTP value.")]
    purpose: Annotated[OtpPurposeCollections, Field(description="The purpose of the OTP, e.g., 'email_verification'.")]
    expires_at: Annotated[datetime, Field(default_factory=lambda: datetime.now(timezone.utc) + timedelta(minutes=10), description="The expiration time of the OTP.")]
    verify_attempts: Annotated[int, Field(default=0, description="The number of verification attempts made.", max_digits=4)]
    max_verify_attempts: Annotated[int, Field(default=3, description="The maximum number of verification attempts allowed.", max_digits=4)]
    verify_locked_until: Annotated[datetime, Field(default=None, description="The time until which the OTP is locked for verification.")]
    resend_count: Annotated[int, Field(default=0, description="The number of times the OTP has been resent.", max_digits=4)]
    max_resend_count: Annotated[int, Field(default=5, description="The maximum number of times the OTP can be resent.", max_digits=4)]
    next_resend_at: Annotated[datetime, Field(default_factory=lambda: datetime.now(timezone.utc) + timedelta(minutes=1), description="The time after which the OTP can be resent.")]
    resend_locked_until: Annotated[datetime, Field(default=None, description="The time until which the OTP is locked for resending.")]
    created_at: Annotated[datetime, Field(default_factory=lambda: datetime.now(timezone.utc), description="The time when the OTP was created.")]

class OtpUpdateSchema(BaseModel):
    model_config = ConfigDict(extra="forbid")
    
    otp_hash: Annotated[str, Field(description="The hashed OTP value.")]
    verify_attempts: Annotated[int, Field(default=0, description="The number of verification attempts made.", max_digits=4)]
    verify_locked_until: Annotated[datetime, Field(default=None, description="The time until which the OTP is locked for verification.")]
    resend_count: Annotated[int, Field(default=0, description="The number of times the OTP has been resent.", max_digits=4)]
    next_resend_at: Annotated[datetime, Field(default_factory=lambda: datetime.now(timezone.utc) + timedelta(minutes=1), description="The time after which the OTP can be resent.")]
    resend_locked_until: Annotated[datetime, Field(default=None, description="The time until which the OTP is locked for resending.")]