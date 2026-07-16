from .base import FaceAuthException


class EmbeddingError(FaceAuthException):
    """Embedding generation failed."""


class EmbeddingGenerationError(EmbeddingError):
    """Unable to generate embedding."""