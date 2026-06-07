from .base_exception import AppException


class UserNotFound(AppException):
    """User not found."""

    status_code = 404
    code = "user_not_found"


class EmailAlreadyExists(AppException):
    """A user with this email already exists."""

    status_code = 409
    code = "email_already_exists"
