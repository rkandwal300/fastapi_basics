"""Register custom exception handlers for the FastAPI application."""
from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from app.exceptions.handlers import validation_exception_handler, user_already_exists_handler
from app.exceptions.custom import UserAlreadyExistsError


def register_exception_handler(app: FastAPI) -> None:
    """Register custom exception handlers for the FastAPI application."""
    app.add_exception_handler(UserAlreadyExistsError, user_already_exists_handler )
    app.add_exception_handler(RequestValidationError, validation_exception_handler)
