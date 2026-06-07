from app.core.base_handler import BaseHandler
from app.custom_exceptions.auth_exceptions import InvalidCredentials
from app.custom_exceptions.user_exceptions import EmailAlreadyExists, UserNotFound
from app.dependencies.security import hash_password
from app.dependencies.uow import UnitOfWork
from app.modules.users.repository import UserRepository
from app.modules.users.schemas import UserOut

from .schemas import LoginRequest, RegisterRequest, TokenResponse
from .service import AuthService


class AuthHandler(BaseHandler):
    def __init__(self, repo: UserRepository, service: AuthService, uow: UnitOfWork):
        super().__init__(uow)
        self._repo = repo
        self._service = service

    async def register(self, payload: RegisterRequest) -> UserOut:
        async with self._uow:
            existing = await self._repo.get_by_email(payload.email)
            if existing is not None:
                raise EmailAlreadyExists()
            user = await self._repo.create(
                {
                    "email": payload.email,
                    "full_name": payload.full_name,
                    "hashed_password": hash_password(payload.password),
                }
            )
            return UserOut.model_validate(user)

    async def login(self, payload: LoginRequest) -> TokenResponse:
        user = await self._repo.get_by_email(payload.email)
        if user is None or not self._service.verify_password(payload.password, user.hashed_password):
            raise InvalidCredentials()
        token = self._service.issue_access_token(user.id)
        return TokenResponse(access_token=token)

    async def get_me(self, user_id: int) -> UserOut:
        user = await self._repo.get(user_id)
        if user is None:
            raise UserNotFound()
        return UserOut.model_validate(user)
