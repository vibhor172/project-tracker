from .base_exception import AppException


class InvalidCredentials(AppException):
    """Invalid email or password."""

    status_code = 401
    code = "invalid_credentials"


class NotAuthenticated(AppException):
    """Authentication required."""

    status_code = 401
    code = "not_authenticated"


class TokenExpired(AppException):
    """Token is invalid or expired."""

    status_code = 401
    code = "token_expired"
