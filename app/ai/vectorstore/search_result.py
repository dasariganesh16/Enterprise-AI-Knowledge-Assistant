from dataclasses import dataclass

from app.ai.embedding.embedded_chunk import EmbeddedChunk


@dataclass(slots=True, frozen=True)
class SearchResult:
    chunk: EmbeddedChunk
    score: float