"""This module contains custom exception classes for the application."""

class UserAlreadyExistsError(Exception):
    """Raised when a signup is attempted with an email that already exists."""
    pass

class InvalidCredentialsError(Exception):
    """Raised when login credentials (email/password) are incorrect."""
    pass

class TokenExpiredError(Exception):
    """Raised when a JWT token has expired."""
    pass
