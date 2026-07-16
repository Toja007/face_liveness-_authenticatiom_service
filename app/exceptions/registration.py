from .base import FaceAuthException


class RegistrationError(FaceAuthException):
    """Base registration exception."""


class UserAlreadyExistsError(RegistrationError):
    """Raised when attempting to register an existing user."""


class RegistrationFailedError(RegistrationError):
    """Raised when registration fails."""