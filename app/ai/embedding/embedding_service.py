from app.ai.chunking.chunk import Chunk
from app.ai.embedding.embedded_chunk import EmbeddedChunk
from app.ai.embedding.embedding_model import EmbeddingModel


class EmbeddingService:

    def __init__(
        self,
        model: EmbeddingModel | None = None,
    ):
        self.model = model or EmbeddingModel()

    def embed(
        self,
        chunks: list[Chunk],
    ) -> list[EmbeddedChunk]:

        texts = [
            chunk.text
            for chunk in chunks
        ]

        vectors = self.model.encode(texts)

        embedded_chunks = []

        for chunk, vector in zip(chunks, vectors):
            embedded_chunks.append(
                EmbeddedChunk(
                    chunk=chunk,
                    embedding=vector,
                )
            )

        for embedded_chunk in embedded_chunks:
            print("=" * 60)
            print(embedded_chunk.chunk.metadata)
        return embedded_chunks
    
    def embed_query(
        self,
        question: str,
    ):
        return self.model.encode_query(
            question,
        )