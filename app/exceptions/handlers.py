"""This module defines custom exception handlers for the FastAPI application."""
from typing import cast
from fastapi import Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from app.schemas.response import AppResponse

def validation_exception_handler(_request: Request, _exception: Exception):
    """This handler is invoked when a request validation error occurs. It returns a JSON response with a status code of 422 and a message indicating that there was a validation error."""
    exc = cast(RequestValidationError, _exception)
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
        content=AppResponse(
            status="error",
            message="Validation error",
            data={error['loc'][-1]:error["msg"] for error in exc.errors()}
        ).model_dump()
    )   

def user_already_exists_handler(_request: Request, _exception:Exception):
    """This handler is invoked when a UserAlreadyExistsError is raised. It returns a JSON response with a status code of 409 and a message indicating that the user already exists."""
    return JSONResponse(
        status_code=status.HTTP_409_CONFLICT,
        content=AppResponse(status="error", message="User already exists.").model_dump()
    )

def user_does_not_exists_handler(_request: Request, _exception:Exception  ):
    """This handler is invoked when user does not exists in db"""
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content=AppResponse(status="error", message="User does not exist.").model_dump()
    )

def invalid_credential_handler(_request: Request, _exception:Exception  ):
    """This handler is invoked when user gives invalid credentials."""
    return JSONResponse(
        status_code=status.HTTP_401_UNAUTHORIZED,
        content=AppResponse(status="error", message="Invalid credentials.").model_dump(),
        headers={"WWW-Authenticate": "Bearer"},
    )


def token_expired_handler(_request: Request, _exception:Exception  ):
    """This handler is invoked when tokens were expired."""
    return JSONResponse(
        status_code=status.HTTP_401_UNAUTHORIZED,
        content=AppResponse(status="error", message="Token expired.").model_dump(),
        headers={"WWW-Authenticate": "Bearer"},
    )

def user_email_is_not_verified_handler(_request: Request, _exception:Exception  ):
    """This handler is invoked when tokens were expired."""
    return JSONResponse(
        status_code=status.HTTP_403_FORBIDDEN,
        content=AppResponse(status="error", message="User email is not verified.").model_dump()
    )
