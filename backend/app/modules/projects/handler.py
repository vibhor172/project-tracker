from app.core.base_handler import BaseHandler
from app.custom_exceptions.project_exceptions import NotProjectOwner, ProjectNotFound
from app.dependencies.uow import UnitOfWork

from .models import Project
from .repository import ProjectRepository
from .schemas import ProjectCreate, ProjectList, ProjectOut, ProjectUpdate


class ProjectHandler(BaseHandler):
    def __init__(self, repo: ProjectRepository, uow: UnitOfWork):
        super().__init__(uow)
        self._repo = repo

    async def create(self, payload: ProjectCreate, owner_id: int) -> ProjectOut:
        async with self._uow:
            project = await self._repo.create({**payload.model_dump(), "owner_id": owner_id})
            return ProjectOut.model_validate(project)

    async def list_owned(self, owner_id: int, offset: int, limit: int) -> ProjectList:
        items = await self._repo.list_by_owner(owner_id, offset=offset, limit=limit)
        total = await self._repo.count_by_owner(owner_id)
        return ProjectList(
            items=[ProjectOut.model_validate(p) for p in items],
            total=total,
        )

    async def get_owned(self, project_id: int, owner_id: int) -> ProjectOut:
        project = await self._require_owned(project_id, owner_id)
        return ProjectOut.model_validate(project)

    async def update(self, project_id: int, owner_id: int, payload: ProjectUpdate) -> ProjectOut:
        async with self._uow:
            project = await self._require_owned(project_id, owner_id)
            project = await self._repo.update(project, payload)
            return ProjectOut.model_validate(project)

    async def delete(self, project_id: int, owner_id: int) -> None:
        async with self._uow:
            project = await self._require_owned(project_id, owner_id)
            await self._repo.delete(project)

    async def _require_owned(self, project_id: int, owner_id: int) -> Project:
        project = await self._repo.get(project_id)
        if project is None:
            raise ProjectNotFound()
        if project.owner_id != owner_id:
            raise NotProjectOwner()
        return project
