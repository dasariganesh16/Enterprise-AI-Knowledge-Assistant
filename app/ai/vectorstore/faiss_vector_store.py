import pickle
from pathlib import Path

import faiss
import numpy as np

from app.ai.embedding.embedded_chunk import EmbeddedChunk
from app.ai.vectorstore.search_result import SearchResult


class FAISSVectorStore:

    def __init__(self):

        self.index: faiss.Index | None = None

        self.chunks: list[EmbeddedChunk] = []

    def __len__(self):

        return len(self.chunks)

    def add(
        self,
        chunk: EmbeddedChunk,
    ):

        if self.index is None:

            dimension = chunk.embedding.shape[0]

            self.index = faiss.IndexFlatIP(
                dimension,
            )

        vector = np.asarray(
            chunk.embedding,
            dtype=np.float32,
        ).reshape(1, -1)

        self.index.add(vector)

        self.chunks.append(chunk)

    def add_many(
        self,
        chunks: list[EmbeddedChunk],
    ):

        if not chunks:
            return

        if self.index is None:

            dimension = chunks[0].embedding.shape[0]

            self.index = faiss.IndexFlatIP(
                dimension,
            )

        vectors = np.vstack(
            [
                chunk.embedding
                for chunk in chunks
            ]
        ).astype(np.float32)

        self.index.add(vectors)

        self.chunks.extend(chunks)

    def search(
        self,
        query_embedding: np.ndarray,
        top_k: int = 5,
    ) -> list[SearchResult]:

        if self.index is None:
            return []

        query = np.asarray(
            query_embedding,
            dtype=np.float32,
        ).reshape(1, -1)

        scores, indices = self.index.search(
            query,
            top_k,
        )

        results: list[SearchResult] = []

        for score, index in zip(
            scores[0],
            indices[0],
        ):

            if index == -1:
                continue

            results.append(
                SearchResult(
                    chunk=self.chunks[index],
                    score=float(score),
                )
            )

        return results

    def save(
        self,
        directory: str = "index",
    ):

        if self.index is None:
            return

        path = Path(directory)

        path.mkdir(
            parents=True,
            exist_ok=True,
        )

        faiss.write_index(
            self.index,
            str(path / "index.faiss"),
        )

        with open(
            path / "metadata.pkl",
            "wb",
        ) as file:

            pickle.dump(
                self.chunks,
                file,
            )

    def load(
        self,
        directory: str = "index",
    ):

        path = Path(directory)

        index_file = path / "index.faiss"

        metadata_file = path / "metadata.pkl"

        if not index_file.exists():
            return

        self.index = faiss.read_index(
            str(index_file),
        )

        with open(
            metadata_file,
            "rb",
        ) as file:

            self.chunks = pickle.load(file)