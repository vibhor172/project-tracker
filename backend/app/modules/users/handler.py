from app.core.base_handler import BaseHandler
from app.custom_exceptions.user_exceptions import UserNotFound
from app.dependencies.uow import UnitOfWork

from .repository import UserRepository
from .schemas import UserOut, UserUpdate


class UserHandler(BaseHandler):
    def __init__(self, repo: UserRepository, uow: UnitOfWork):
        super().__init__(uow)
        self._repo = repo

    async def get(self, user_id: int) -> UserOut:
        user = await self._repo.get(user_id)
        if user is None:
            raise UserNotFound()
        return UserOut.model_validate(user)

    async def update(self, user_id: int, payload: UserUpdate) -> UserOut:
        async with self._uow:
            user = await self._repo.get(user_id)
            if user is None:
                raise UserNotFound()
            user = await self._repo.update(user, payload)
            return UserOut.model_validate(user)
