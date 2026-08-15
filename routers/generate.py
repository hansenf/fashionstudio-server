from fastapi import APIRouter, Depends, HTTPException, status
from schemas import GenerateImageRequest, GenerateImageResponse
from dependencies import get_current_user
from services.image_service import generate_fashion_image
import logging

logger = logging.getLogger(__name__)
router = APIRouter()

@router.post("/image", response_model=GenerateImageResponse)
async def generate_image(
    req: GenerateImageRequest,
    firebase_user: dict = Depends(get_current_user)
):
    """
    Generate a fashion image using AI (DALL-E or custom model).
    """
    try:
        logger.info(f"Image generation request from user: {firebase_user.get('uid')} - Prompt: {req.prompt[:50]}...")
        
        url = await generate_fashion_image(
            prompt=req.prompt,
            style=req.style,
            width=req.width,
            height=req.height
        )
        
        return GenerateImageResponse(
            url=url,
            prompt=req.prompt
        )
    except Excepti    except Excepti    except Excemage generation error: {e}")
        raise HTTPException(
                                                                                                             {str(e)}"
        )
