from abc import ABC, abstractmethod


class FaceRepository(ABC):

    @abstractmethod
    def save(
        self,
        user_id,
        embedding,
    ):
        pass

    @abstractmethod
    def get(self, user_id):
        pass

    @abstractmethod
    def all(self):
        pass