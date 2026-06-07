from .base_exception import AppException


class ProjectNotFound(AppException):
    """Project not found."""

    status_code = 404
    code = "project_not_found"


class NotProjectOwner(AppException):
    """You do not own this project."""

    status_code = 403
    code = "not_project_owner"
