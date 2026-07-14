import numpy as np


class Similarity:

    @staticmethod
    def cosine(
        query: np.ndarray,
        embeddings: np.ndarray,
    ) -> np.ndarray:
        return embeddings @ query