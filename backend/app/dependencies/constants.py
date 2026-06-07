"""Fixed strings, enums, and defaults."""
from enum import Enum


class ProjectStatus(str, Enum):
    ACTIVE = "active"
    ARCHIVED = "archived"


class TableName:
    USERS = "users"
    PROJECTS = "projects"


# Pagination defaults
DEFAULT_PAGE_SIZE = 50
MAX_PAGE_SIZE = 100

# Auth
TOKEN_TYPE = "bearer"
