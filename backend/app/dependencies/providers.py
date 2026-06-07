"""DI providers — centralized wiring (Factory).

Every router imports its handler provider from here. Providers build the
dependency graph: session → repository + UoW → handler.
"""
from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.ext.asyncio import AsyncSession

from app.custom_exceptions.auth_exceptions import NotAuthenticated, TokenExpired
from app.dependencies.database import get_session
from app.dependencies.security import decode_access_token
from app.dependencies.uow import UnitOfWork
from app.modules.auth.handler import AuthHandler
from app.modules.auth.service import AuthService
from app.modules.dashboard.handler import DashboardHandler
from app.modules.projects.handler import ProjectHandler
from app.modules.projects.repository import ProjectRepository
from app.modules.users.handler import UserHandler
from app.modules.users.repository import UserRepository
from app.modules.users.schemas import UserContext

_bearer = HTTPBearer(auto_error=False)


def get_uow(session: AsyncSession = Depends(get_session)) -> UnitOfWork:
    return UnitOfWork(session)


# --- Repositories ---
def get_user_repository(session: AsyncSession = Depends(get_session)) -> UserRepository:
    return UserRepository(session)


def get_project_repository(session: AsyncSession = Depends(get_session)) -> ProjectRepository:
    return ProjectRepository(session)


# --- Handlers ---
def get_auth_handler(
    repo: UserRepository = Depends(get_user_repository),
    uow: UnitOfWork = Depends(get_uow),
) -> AuthHandler:
    return AuthHandler(repo=repo, service=AuthService(), uow=uow)


def get_user_handler(
    repo: UserRepository = Depends(get_user_repository),
    uow: UnitOfWork = Depends(get_uow),
) -> UserHandler:
    return UserHandler(repo=repo, uow=uow)


def get_project_handler(
    repo: ProjectRepository = Depends(get_project_repository),
    uow: UnitOfWork = Depends(get_uow),
) -> ProjectHandler:
    return ProjectHandler(repo=repo, uow=uow)


def get_dashboard_handler(
    project_repo: ProjectRepository = Depends(get_project_repository),
) -> DashboardHandler:
    return DashboardHandler(project_repo=project_repo)


# --- Auth ---
async def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(_bearer),
    repo: UserRepository = Depends(get_user_repository),
) -> UserContext:
    if credentials is None or not credentials.credentials:
        raise NotAuthenticated()
    subject = decode_access_token(credentials.credentials)
    if subject is None:
        raise TokenExpired()
    user = await repo.get(int(subject))
    if user is None:
        raise TokenExpired()
    return UserContext(id=user.id, email=user.email)
