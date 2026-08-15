from fastapi import APIRouter, Depends, HTTPException, status
from schemas import ChatRequest, ChatResponse
from dependencies import get_current_user
from services.llm_service import process_fashion_chat
import logging

logger = logging.getLogger(__name__)
router = APIRouter()

@router.post("/", response_model=ChatResponse)
async def chat(
    req: ChatRequest,
    firebase_user: dict = Depends(get_current_user)
):
    """
    Send a message to the AI fashion assistant.
    The AI will respond with natural language and canvas actions.
    """
    try:
        logger.info(f"Chat request from user: {firebase_user.get('uid')} - Message: {req.message[:50]}...")
        
        reply, actions = await process_fashion_chat(
            message=req.message,
            layers=req.layers,
            history=req.history,
        )
        
        return ChatResponse(
            reply=reply,
            actions=actions
        )
    except Exception as e:
        logger.error(f"Chat error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"AI service error: {str(e)}"
        )