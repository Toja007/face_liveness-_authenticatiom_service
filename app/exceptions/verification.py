from .base import FaceAuthException


class VerificationError(FaceAuthException):
    """Base verification exception."""


class FaceVerificationError(VerificationError):
    """Probe face does not match enrolled face."""


class SimilarityTooLowError(VerificationError):
    """Similarity score below threshold."""