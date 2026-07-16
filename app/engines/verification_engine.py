from app.utils.similarity import cosine_similarity


class VerificationEngine:
    """
    Compares two face embeddings.
    """

    def __init__(self, threshold=0.60):
        self.threshold = threshold

    def verify(self, probe_embedding, reference_embedding):

        score = cosine_similarity(
            probe_embedding,
            reference_embedding,
        )

        return {
            "matched": score >= self.threshold,
            "score": score,
        }