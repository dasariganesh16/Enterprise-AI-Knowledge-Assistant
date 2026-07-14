from dataclasses import dataclass

import numpy as np

from app.ai.chunking.chunk import Chunk


@dataclass(slots=True, frozen=True)
class EmbeddedChunk:
    chunk: Chunk
    embedding: np.ndarray
    