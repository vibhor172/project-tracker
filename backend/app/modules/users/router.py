from fastapi import APIRouter, Depends

from app.dependencies.providers import get_current_user, get_user_handler

from .handler import UserHandler
from .schemas import UserContext, UserOut, UserUpdate

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me", response_model=UserOut)
async def get_me(
    current_user: UserContext = Depends(get_current_user),
    handler: UserHandler = Depends(get_user_handler),
) -> UserOut:
    return await handler.get(current_user.id)


@router.patch("/me", response_model=UserOut)
async def update_me(
    payload: UserUpdate,
    current_user: UserContext = Depends(get_current_user),
    handler: UserHandler = Depends(get_user_handler),
) -> UserOut:
    return await handler.update(current_user.id, payload)


@router.get("/{user_id}", response_model=UserOut)
async def get_user(
    user_id: int,
    current_user: UserContext = Depends(get_current_user),
    handler: UserHandler = Depends(get_user_handler),
) -> UserOut:
    return await handler.get(user_id)
