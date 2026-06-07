"""Generic CRUD repository (Template Method + Generics).

The ONLY layer that touches the SQLAlchemy session. Never commits — the
Unit of Work owns the transaction boundary.
"""
from typing import Any, Generic, TypeVar

from pydantic import BaseModel
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

ModelT = TypeVar("ModelT")
CreateT = TypeVar("CreateT", bound=BaseModel)
UpdateT = TypeVar("UpdateT", bound=BaseModel)


class BaseRepository(Generic[ModelT, CreateT, UpdateT]):
    model: type[ModelT]

    def __init__(self, session: AsyncSession):
        self._session = session

    async def get(self, id_: int) -> ModelT | None:
        return await self._session.get(self.model, id_)

    async def list(self, offset: int = 0, limit: int = 50) -> list[ModelT]:
        res = await self._session.execute(select(self.model).offset(offset).limit(limit))
        return list(res.scalars().all())

    async def count(self) -> int:
        res = await self._session.execute(select(func.count()).select_from(self.model))
        return int(res.scalar_one())

    async def create(self, data: CreateT | dict[str, Any]) -> ModelT:
        values = data if isinstance(data, dict) else data.model_dump()
        obj = self.model(**values)
        self._session.add(obj)
        await self._session.flush()  # no commit — UoW commits
        return obj

    async def update(self, obj: ModelT, data: UpdateT | dict[str, Any]) -> ModelT:
        values = data if isinstance(data, dict) else data.model_dump(exclude_unset=True)
        for key, value in values.items():
            setattr(obj, key, value)
        await self._session.flush()
        return obj

    async def delete(self, obj: ModelT) -> None:
        await self._session.delete(obj)
        await self._session.flush()
