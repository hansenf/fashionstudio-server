from fastapi import APIRouter, Depends, HTTPException
from dependencies import get_current_user
from schemas import UserResponse

router = APIRouter()

@router.get("/me", response_model=UserResponse)
async def get_me(user: dict = Depends(get_current_user)):
    """
    Get the current authenticated user's information.
    """
    return {
        "uid": user.get("uid"),
        "email": user.get("email"),
        "name": user.get("name"),
    }

@router.post("/verify")
async def verify_token(user: dict = Depends(get_current_user)):
    """
    Verify that the token is valid and return user data.
    """
    return {
        "valid": True,
        "uid": user.get("uid"),
        "email": user.get("email"),
    }
