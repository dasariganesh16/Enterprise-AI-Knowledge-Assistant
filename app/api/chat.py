from fastapi import APIRouter, Depends

from app.dependencies.services import get_chat_service
from app.schemas.chat import (
    ChatRequest,
    ChatResponse,
)
from app.services.chat_service import ChatService

router = APIRouter(
    prefix="/chat",
    tags=["Chat"],
)


@router.post(
    "",
    response_model=ChatResponse,
)
def chat(
    request: ChatRequest,
    chat_service: ChatService = Depends(
        get_chat_service,
    ),
):

    return chat_service.chat(
    document_id=request.document_id,
    question=request.question,
    )   