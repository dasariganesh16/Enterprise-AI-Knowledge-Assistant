from app.dependencies.ai import (
    get_chunker,
    get_embedding_service,
    get_vector_store,
)
from app.services.indexing_service import IndexingService
from app.services.retrieval_service import RetrievalService
from app.dependencies.ai import get_gemini_client
from app.services.chat_service import ChatService

def get_indexing_service() -> IndexingService:
    return IndexingService(
        chunker=get_chunker(),
        embedding_service=get_embedding_service(),
        vector_store=get_vector_store(),
    )
    
def get_retrieval_service() -> RetrievalService:
    return RetrievalService(
        embedding_service=get_embedding_service(),
        vector_store=get_vector_store(),
    )
    
    
def get_chat_service() -> ChatService:
    return ChatService(
        retrieval_service=get_retrieval_service(),
        gemini_client=get_gemini_client(),
    )