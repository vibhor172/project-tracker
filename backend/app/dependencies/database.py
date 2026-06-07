"""Async engine + session factory (Factory/Singleton)."""
from collections.abc import AsyncIterator

from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from app.dependencies.config import get_settings

_settings = get_settings()

engine: AsyncEngine = create_async_engine(_settings.database_url, future=True)

session_factory: async_sessionmaker[AsyncSession] = async_sessionmaker(
    bind=engine,
    expire_on_commit=False,
    autoflush=False,
)


async def get_session() -> AsyncIterator[AsyncSession]:
    """Yield a request-scoped session (FastAPI dependency)."""
    async with session_factory() as session:
        yield session


async def init_models() -> None:
    """Create tables for local/dev (SQLite). Use Alembic in production."""
    from app.core.base_model import Base

    # Import models so they register on Base.metadata before create_all.
    from app.modules.projects import models as _project_models  # noqa: F401
    from app.modules.users import models as _user_models  # noqa: F401

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
