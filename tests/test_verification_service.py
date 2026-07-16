import numpy as np

from app.services.verification_service import VerificationService
from app.domain.embedding import EmbeddingResult
from app.domain.pipeline import PipelineContext


def test_verification_service():

    embedding = np.random.rand(512)

    context = PipelineContext()

    context.embedding = EmbeddingResult(
        vector=embedding
    )

    service = VerificationService()

    context = service.verify(
        context,
        embedding,
    )

    assert context.verification.matched