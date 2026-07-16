from abc import ABC, abstractmethod
import numpy as np


class EmbeddingRepository(ABC):
    """
    Interface for embedding storage.
    """

    @abstractmethod
    def save(self, user_id: str, embedding: np.ndarray):
        pass

    @abstractmethod
    def load(self, user_id: str) -> np.ndarray | None:
        pass

    @abstractmethod
    def exists(self, user_id: str) -> bool:
        pass

    @abstractmethod
    def delete(self, user_id: str):
        pass