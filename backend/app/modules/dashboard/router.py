from fastapi import APIRouter, Depends

from app.dependencies.providers import get_current_user, get_dashboard_handler
from app.modules.users.schemas import UserContext

from .handler import DashboardHandler
from .schemas import DashboardSummary

router = APIRouter(prefix="/dashboard", tags=["dashboard"])


@router.get("/summary", response_model=DashboardSummary)
async def get_summary(
    current_user: UserContext = Depends(get_current_user),
    handler: DashboardHandler = Depends(get_dashboard_handler),
) -> DashboardSummary:
    return await handler.summary(current_user.id)
