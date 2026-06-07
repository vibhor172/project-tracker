from fastapi import APIRouter, Depends

from app.dependencies.providers import get_auth_handler, get_current_user
from app.modules.users.schemas import UserContext, UserOut

from .handler import AuthHandler
from .schemas import LoginRequest, RegisterRequest, TokenResponse

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=UserOut, status_code=201)
async def register(
    payload: RegisterRequest,
    handler: AuthHandler = Depends(get_auth_handler),
) -> UserOut:
    return await handler.register(payload)


@router.post("/login", response_model=TokenResponse)
async def login(
    payload: LoginRequest,
    handler: AuthHandler = Depends(get_auth_handler),
) -> TokenResponse:
    return await handler.login(payload)


@router.get("/me", response_model=UserOut)
async def me(
    current_user: UserContext = Depends(get_current_user),
    handler: AuthHandler = Depends(get_auth_handler),
) -> UserOut:
    return await handler.get_me(current_user.id)
