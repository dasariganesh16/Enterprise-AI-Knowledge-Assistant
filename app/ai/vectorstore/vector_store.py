import numpy as np

from app.ai.embedding.embedded_chunk import EmbeddedChunk
from app.ai.vectorstore.similarity import Similarity
from app.ai.vectorstore.search_result import SearchResult

class VectorStore:

    def __init__(self):

        self.embeddings: np.ndarray | None = None

        self.chunks: list[EmbeddedChunk] = []

    def __len__(self):

        return len(self.chunks)

    def add(
        self,
        chunk: EmbeddedChunk,
    ):

        if self.embeddings is None:
            self.embeddings = chunk.embedding.reshape(1, -1)

        else:
            self.embeddings = np.vstack(
                (
                    self.embeddings,
                    chunk.embedding,
                )
            )

        self.chunks.append(chunk)

    def add_many(
        self,
        chunks: list[EmbeddedChunk],
    ):

        if not chunks:
            return

        vectors = np.vstack(
            [
                chunk.embedding
                for chunk in chunks
            ]
        )

        if self.embeddings is None:
            self.embeddings = vectors
        else:
            self.embeddings = np.vstack(
                (
                    self.embeddings,
                    vectors,
                )
            )

        self.chunks.extend(chunks)

    def search(
        self,
        query_embedding: np.ndarray,
        top_k: int = 5,
    ) -> list[SearchResult]:

        if self.embeddings is None or len(self.chunks) == 0:
            return []

        scores = Similarity.cosine(
            query_embedding,
            self.embeddings,
        )

        indices = np.argsort(scores)[::-1][:top_k]

        results: list[SearchResult] = []

        for index in indices:
            results.append(
                SearchResult(
                    chunk=self.chunks[index],
                    score=float(scores[index]),
                )
            )

        return results