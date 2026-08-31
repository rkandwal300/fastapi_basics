"""Register custom exception handlers for the FastAPI application."""
from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from app.exceptions.handlers import validation_exception_handler, user_already_exists_handler, user_does_not_exists_handler, invalid_credential_handler, token_expired_handler, user_email_is_not_verified_handler
from app.exceptions.custom import UserAlreadyExistsError, InvalidCredentialsError, UserDoesNotExistsError,TokenExpiredError, EmailIsNotVerified


def register_exception_handler(app: FastAPI) -> None:
    """Register custom exception handlers for the FastAPI application."""
    app.add_exception_handler(UserAlreadyExistsError, user_already_exists_handler )
    app.add_exception_handler(RequestValidationError, validation_exception_handler)
    app.add_exception_handler(UserDoesNotExistsError, user_does_not_exists_handler)
    app.add_exception_handler(InvalidCredentialsError, invalid_credential_handler)
    app.add_exception_handler(TokenExpiredError, token_expired_handler)
    app.add_exception_handler(EmailIsNotVerified, user_email_is_not_verified_handler)
