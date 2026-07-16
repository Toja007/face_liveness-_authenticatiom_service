from .base import FaceAuthException


class FaceDetectionError(FaceAuthException):
    """Face detection failed."""


class NoFaceDetectedError(FaceDetectionError):
    """No face found in image."""


class MultipleFacesDetectedError(FaceDetectionError):
    """More than one face detected."""


class FaceTooSmallError(FaceDetectionError):
    """Detected face is too small."""