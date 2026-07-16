import numpy as np

from app.engines.verification_engine import VerificationEngine


def test_same_embedding():

    engine = VerificationEngine()

    embedding = np.random.rand(512)

    result = engine.verify(
        embedding,
        embedding,
    )

    assert result["matched"] is True


def test_different_embedding():

    engine = VerificationEngine(threshold=0.8)

    emb1 = np.random.rand(512)
    emb2 = np.random.rand(512)

    result = engine.verify(
        emb1,
        emb2,
    )

    assert isinstance(result["matched"], bool)
    assert 0 <= result["score"] <= 1