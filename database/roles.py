from enum import Enum

class Roles(str, Enum):
    """Enum class representing user roles."""
    ADMIN = "admin"
    USER = "user"