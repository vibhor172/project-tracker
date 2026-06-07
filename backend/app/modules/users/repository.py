from sqlalchemy import select

from app.core.base_repository import BaseRepository

from .models import User
from .schemas import UserCreate, UserUpdate


class UserRepository(BaseRepository[User, UserCreate, UserUpdate]):
    model = User

    async def get_by_email(self, email: str) -> User | None:
        res = await self._session.execute(select(User).where(User.email == email))
        return res.scalar_one_or_none()
