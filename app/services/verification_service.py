from app.domain.verification import VerificationResult
from app.engines.verification_engine import VerificationEngine
from app.exceptions.verification import FaceVerificationError


class VerificationService:

    def __init__(self):

        self.engine = VerificationEngine()

    def verify(self, context, reference_embedding):

        result = self.engine.verify(
            probe_embedding=context.embedding.vector,
            reference_embedding=reference_embedding,
        )

        context.verification = VerificationResult(
            matched=result["matched"],
            similarity=result["score"],
        )

        if not context.verification.matched:
            raise FaceVerificationError(
                "Face verification failed."
            )

        return context