from app.ai.llm.gemini_client import GeminiClient
from app.ai.prompt.prompt_builder import PromptBuilder
from app.schemas.chat import (
    ChatResponse,
    SourceResponse,
)
from app.services.retrieval_service import RetrievalService


class ChatService:

    def __init__(
        self,
        retrieval_service: RetrievalService,
        gemini_client: GeminiClient,
    ):
        self.retrieval_service = retrieval_service
        self.gemini_client = gemini_client

    def chat(
        self,
        document_id: int,
        question: str,
    ) -> ChatResponse:

        search_results = self.retrieval_service.retrieve(
            question=question,
            document_id=document_id,
        )

        prompt = PromptBuilder.build(
            question=question,
            search_results=search_results,
        )

        answer = self.gemini_client.generate(
            prompt=prompt,
        )

        sources = [
            SourceResponse(
                chunk_index=result.chunk.chunk.index,
                score=result.score,
                text=result.chunk.chunk.text,
            )
            for result in search_results
        ]

        return ChatResponse(
            answer=answer,
            sources=sources,
        )