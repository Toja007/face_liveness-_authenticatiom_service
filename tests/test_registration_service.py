import numpy as np

from app.services.registration_service import RegistrationService
from app.domain.embedding import EmbeddingResult
from app.domain.pipeline import PipelineContext

import pytest

from app.exceptions.registration import UserAlreadyExistsError


class FakeRepository:

    def __init__(self):

        self.storage = {}

    def save(self, user_id, embedding):

        self.storage[user_id] = embedding

    def exists(self, user_id):

        return user_id in self.storage

    def load(self, user_id):

        return self.storage.get(user_id)

    def delete(self, user_id):

        self.storage.pop(user_id, None)


def test_registration():

    repository = FakeRepository()

    service = RegistrationService(repository)

    context = PipelineContext()

    context.embedding = EmbeddingResult(
        vector=np.random.rand(512)
    )

    service.register(
        "user1",
        context
    )

    assert repository.exists("user1")

def test_duplicate_registration():

    repository = FakeRepository()

    service = RegistrationService(repository)

    context = PipelineContext()

    context.embedding = EmbeddingResult(
        vector=np.random.rand(512)
    )

    service.register(
        "user1",
        context
    )

    with pytest.raises(UserAlreadyExistsError):

        service.register(
            "user1",
            context
        )    