from .base import FaceAuthException


class RepositoryError(FaceAuthException):
    """Database error."""


class DatabaseConnectionError(RepositoryError):
    """Database unavailable."""


class UserNotFoundError(RepositoryError):
    """Embedding not found."""


class SaveEmbeddingError(RepositoryError):
    """Failed to save embedding."""