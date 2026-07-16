from .base import FaceAuthException


class AuthenticationError(FaceAuthException):
    """Base authentication exception."""


class UserNotRegisteredError(AuthenticationError):
    """User has not enrolled."""


class AuthenticationFailedError(AuthenticationError):
    """Authentication failed."""