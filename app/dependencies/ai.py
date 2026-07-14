from app.ai.chunking.recursive_chunker import RecursiveChunker
from app.ai.embedding.embedding_service import EmbeddingService
from app.ai.vectorstore.faiss_vector_store import FAISSVectorStore
from app.ai.llm.gemini_client import GeminiClient

_vector_store = FAISSVectorStore()
_embedding_service = EmbeddingService()
_chunker = RecursiveChunker()
_gemini_client = GeminiClient()


def get_vector_store() -> FAISSVectorStore:
    return _vector_store


def get_embedding_service() -> EmbeddingService:
    return _embedding_service


def get_chunker() -> RecursiveChunker:
    return _chunker

def get_gemini_client() -> GeminiClient:
    return _gemini_client