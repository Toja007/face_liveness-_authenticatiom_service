import numpy as np


class MatcherEngine:

    def cosine_similarity(
        self,
        embedding1: np.ndarray,
        embedding2: np.ndarray,
    ) -> float:

        embedding1 = embedding1.astype(np.float32)
        embedding2 = embedding2.astype(np.float32)

        similarity = np.dot(
            embedding1,
            embedding2,
        ) / (
            np.linalg.norm(embedding1)
            * np.linalg.norm(embedding2)
        )

        return float(similarity)