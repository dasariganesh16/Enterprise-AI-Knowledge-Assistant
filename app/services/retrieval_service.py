from app.ai.embedding.embedding_service import EmbeddingService
from app.ai.vectorstore.search_result import SearchResult
from app.ai.vectorstore.faiss_vector_store import FAISSVectorStore


class RetrievalService:

    def __init__(
        self,
        embedding_service: EmbeddingService,
        vector_store: FAISSVectorStore,
    ):
        self.embedding_service = embedding_service
        self.vector_store = vector_store

    def retrieve(
        self,
        question: str,
        document_id: int,
        top_k: int = 5,
    ) -> list[SearchResult]:

        query_embedding = self.embedding_service.embed_query(
            question,
        )

        candidates = self.vector_store.search(
            query_embedding=query_embedding,
            top_k=20,
        )

        results = []

        for candidate in candidates:

            if (
                candidate.chunk.chunk.metadata.get("document_id")
                == document_id
            ):
                results.append(candidate)

            if len(results) == top_k:
                break

        return results