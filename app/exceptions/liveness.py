from .base import FaceAuthException


class LivenessError(FaceAuthException):
    """Liveness detection failed."""


class SpoofDetectedError(LivenessError):
    """Presentation attack detected."""


class LowLivenessConfidenceError(LivenessError):
    """Liveness confidence below threshold."""