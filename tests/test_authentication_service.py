import numpy as np
import pytest

from app.domain.embedding import EmbeddingResult
from app.domain.pipeline import PipelineContext
from app.exceptions.verification import FaceVerificationError
from app.services.authentication_service import AuthenticationService
from app.services.verification_service import VerificationService


class FakeRepository:
    def __init__(self):
        self.storage = {}

    def save(self, user_id, embedding):
        self.storage[user_id] = embedding

    def load(self, user_id):
        return self.storage.get(user_id)

    def exists(self, user_id):
        return user_id in self.storage

    def delete(self, user_id):
        self.storage.pop(user_id, None)


class TestAuthentication:
    def test_authentication_success(self):
        repository = FakeRepository()
        embedding = np.ones(512)
        repository.save("Precious", embedding)

        verifier = VerificationService()
        service = AuthenticationService(repository, verifier)

        context = PipelineContext()
        context.embedding = EmbeddingResult(vector=embedding.copy())

        context = service.authenticate("Precious", context)
        assert context.verification.matched

    def test_user_not_found(self):
        repository = FakeRepository()
        verifier = VerificationService()
        service = AuthenticationService(repository, verifier)

        context = PipelineContext()
        context.embedding = EmbeddingResult(vector=np.ones(512)*-1)

        with pytest.raises(FaceVerificationError):
            service.authenticate("unknown", context)

    def test_authentication_failure(self):
        repository = FakeRepository()
        repository.save("precious", np.ones(512))

        verifier = VerificationService()
        service = AuthenticationService(repository, verifier)

        context = PipelineContext()
        context.embedding = EmbeddingResult(vector=np.ones(512)*-1)

        with pytest.raises(FaceVerificationError):
            service.authenticate(
                "precious",
                context
            )
