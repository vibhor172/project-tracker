"""Test fixtures: in-memory SQLite, app with overridden session, async client."""
from collections.abc import AsyncIterator

import pytest_asyncio
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from app.core.base_model import Base
from app.dependencies.database import get_session
from app.main import create_app

# Import models so metadata is populated before create_all.
from app.modules.projects import models as _project_models  # noqa: F401
from app.modules.users import models as _user_models  # noqa: F401


@pytest_asyncio.fixture
async def session_maker() -> AsyncIterator[async_sessionmaker[AsyncSession]]:
    engine = create_async_engine("sqlite+aiosqlite:///:memory:")
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    maker = async_sessionmaker(engine, expire_on_commit=False, autoflush=False)
    yield maker
    await engine.dispose()


@pytest_asyncio.fixture
async def client(session_maker: async_sessionmaker[AsyncSession]) -> AsyncIterator[AsyncClient]:
    app = create_app()

    async def override_get_session() -> AsyncIterator[AsyncSession]:
        async with session_maker() as session:
            yield session

    app.dependency_overrides[get_session] = override_get_session
    # Skip the table-creation lifespan; the fixture already created them.
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test/api/v1") as ac:
        yield ac


@pytest_asyncio.fixture
async def auth_headers(client: AsyncClient) -> dict[str, str]:
    await client.post(
        "/auth/register",
        json={"email": "u@example.com", "fullName": "U", "password": "password123"},
    )
    res = await client.post(
        "/auth/login", json={"email": "u@example.com", "password": "password123"}
    )
    token = res.json()["accessToken"]
    return {"Authorization": f"Bearer {token}"}
