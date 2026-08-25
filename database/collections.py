from enum import Enum

class Collections(str, Enum):
    """Enum for MongoDB collection names."""
    USERS = "users"