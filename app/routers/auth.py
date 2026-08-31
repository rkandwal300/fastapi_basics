"""Auth endpoints for user signing in and signing up."""
from fastapi import APIRouter, Depends

from app.schemas.response import AppResponse
from app.schemas.user import CreateUserPayload, LoginPayload
from app.schemas.token import RefreshTokenPayload, TokenResponse, AccessTokenSchema
from app.dependencies.auth import CurrentUser, VerifiedUser, RequireRole

from app.services.user_service import UserService  
from app.dependencies.user import get_user_service

from typing import Any

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/signup")
async def signup(
    body: CreateUserPayload,
    service: UserService = Depends(get_user_service)
    ) -> AppResponse[TokenResponse]:
    """This endpoint used to create new user in db."""
    auth_tokens = await service.create_user(user_data=body)
    return AppResponse(
            status="ok",
            message="User signed up successfully.",
            data=auth_tokens
        )

@router.post("/login")
async def login(
    payload:LoginPayload,
    service: UserService = Depends(get_user_service)
    ):
        auth_tokens = await service.login(payload=payload)
        return AppResponse(
                status="ok",
                message="Logged successfully.",
                data=auth_tokens
            )

@router.post("/refresh-token")
async def generate_new_tokens(
    body:RefreshTokenPayload,
    service: UserService= Depends(get_user_service)
    ) ->AppResponse[TokenResponse]:
    """This endpoint generates new access and refresh tokens"""
    auth_tokens = await service.generate_new_tokens(payload=body)
    return AppResponse(
            status="ok",
            message="Tokens generated successfully.",
            data=auth_tokens
        )

@router.post("/otp-generate")
async def generate_otp(body:Any, user: AccessTokenSchema=Depends(CurrentUser())):
    return {
        "message":"OTP generated successfully"
    }

@router.post("/otp-verify")
async def verify_otp(body:Any, user: AccessTokenSchema=Depends(CurrentUser())):
    return {
        "message":"OTP generated successfully"
    }

@router.get("/private-endpoint")
async def private_api(user: AccessTokenSchema=Depends(VerifiedUser())):
    return {
        "message":"OTP verify successfully"
    }

@router.get("/private-endpoint-role")
async def private_api_role(user: AccessTokenSchema= Depends(RequireRole(["admin"]))):
    return {
        "message":"OTP generated successfully"
    }


