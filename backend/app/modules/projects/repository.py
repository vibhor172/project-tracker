from sqlalchemy import func, select

from app.core.base_repository import BaseRepository

from .models import Project
from .schemas import ProjectCreate, ProjectUpdate


class ProjectRepository(BaseRepository[Project, ProjectCreate, ProjectUpdate]):
    model = Project

    async def list_by_owner(
        self, owner_id: int, offset: int = 0, limit: int = 50
    ) -> list[Project]:
        res = await self._session.execute(
            select(Project)
            .where(Project.owner_id == owner_id)
            .order_by(Project.created_at.desc())
            .offset(offset)
            .limit(limit)
        )
        return list(res.scalars().all())

    async def count_by_owner(self, owner_id: int) -> int:
        res = await self._session.execute(
            select(func.count()).select_from(Project).where(Project.owner_id == owner_id)
        )
        return int(res.scalar_one())

    async def recent_by_owner(self, owner_id: int, limit: int = 5) -> list[Project]:
        return await self.list_by_owner(owner_id, offset=0, limit=limit)
