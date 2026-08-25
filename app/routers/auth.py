"""Auth endpoints for user signing in and signing up."""
from typing import Any
from fastapi import APIRouter, Depends
from app.schemas.response import AppResponse
from app.schemas.user import CreateUserPayload

from app.services.user_service import UserService 
from app.dependencies.user import get_user_service

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/signup")
async def signup(body: CreateUserPayload, service: UserService = Depends(get_user_service)) -> AppResponse[dict[str, Any]]:
    """This endpoint allows a new user to sign up by providing their details."""
    user_data = await service.create_user(user_data=body)
    return AppResponse(
            status="ok",
            message="User signed up successfully.",
            data=user_data
        )
