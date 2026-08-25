"""This module defines custom exception handlers for the FastAPI application."""
from typing import cast
from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from app.schemas.response import AppResponse

def validation_exception_handler(_request: Request, _exception: Exception ):
    """This handler is invoked when a request validation error occurs. It returns a JSON response with a status code of 422 and a message indicating that there was a validation error."""
    exc = cast(RequestValidationError, _exception)
    return JSONResponse(
        status_code=422,
        content=AppResponse(
            status="error",
            message="Validation error",
            data={error['loc'][-1]:error["msg"] for error in exc.errors()}
        ).model_dump()
    )   

def user_already_exists_handler(_request: Request, _exception:Exception  ):
    """This handler is invoked when a UserAlreadyExistsError is raised. It returns a JSON response with a status code of 409 and a message indicating that the user already exists."""
    return JSONResponse(
        status_code=409,
        content=AppResponse(status="error", message="User already exists.").model_dump()
    )
