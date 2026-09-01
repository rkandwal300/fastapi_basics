from enum import Enum

class Collections(str, Enum):
    """Enum for MongoDB collection names."""
    USERS = "users"

class OtpPurposeCollections(str, Enum):
    """Enum for OTP-related MongoDB collection names."""
    EMAIL_VERIFICATION = "email_verification"