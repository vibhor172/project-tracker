from fastapi import APIRouter, Depends, Query, Response

from app.dependencies.constants import DEFAULT_PAGE_SIZE, MAX_PAGE_SIZE
from app.dependencies.providers import get_current_user, get_project_handler
from app.modules.users.schemas import UserContext

from .handler import ProjectHandler
from .schemas import ProjectCreate, ProjectList, ProjectOut, ProjectUpdate

router = APIRouter(prefix="/projects", tags=["projects"])


@router.get("", response_model=ProjectList)
async def list_projects(
    offset: int = Query(0, ge=0),
    limit: int = Query(DEFAULT_PAGE_SIZE, ge=1, le=MAX_PAGE_SIZE),
    current_user: UserContext = Depends(get_current_user),
    handler: ProjectHandler = Depends(get_project_handler),
) -> ProjectList:
    return await handler.list_owned(current_user.id, offset=offset, limit=limit)


@router.post("", response_model=ProjectOut, status_code=201)
async def create_project(
    payload: ProjectCreate,
    current_user: UserContext = Depends(get_current_user),
    handler: ProjectHandler = Depends(get_project_handler),
) -> ProjectOut:
    return await handler.create(payload, owner_id=current_user.id)


@router.get("/{project_id}", response_model=ProjectOut)
async def get_project(
    project_id: int,
    current_user: UserContext = Depends(get_current_user),
    handler: ProjectHandler = Depends(get_project_handler),
) -> ProjectOut:
    return await handler.get_owned(project_id, owner_id=current_user.id)


@router.patch("/{project_id}", response_model=ProjectOut)
async def update_project(
    project_id: int,
    payload: ProjectUpdate,
    current_user: UserContext = Depends(get_current_user),
    handler: ProjectHandler = Depends(get_project_handler),
) -> ProjectOut:
    return await handler.update(project_id, current_user.id, payload)


@router.delete("/{project_id}", status_code=204)
async def delete_project(
    project_id: int,
    current_user: UserContext = Depends(get_current_user),
    handler: ProjectHandler = Depends(get_project_handler),
) -> Response:
    await handler.delete(project_id, owner_id=current_user.id)
    return Response(status_code=204)
