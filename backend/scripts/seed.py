"""Seed a demo user + sample projects so the app is usable immediately.

Run from the backend/ directory:  python -m scripts.seed

Login with:  demo@example.com / password123
"""
import asyncio

from sqlalchemy import select

from app.dependencies.constants import ProjectStatus
from app.dependencies.database import init_models, session_factory
from app.dependencies.security import hash_password
from app.modules.projects.models import Project
from app.modules.users.models import User

DEMO_EMAIL = "demo@example.com"
DEMO_PASSWORD = "password123"


async def seed() -> None:
    await init_models()
    async with session_factory() as session:
        existing = await session.execute(select(User).where(User.email == DEMO_EMAIL))
        if existing.scalar_one_or_none() is not None:
            print(f"Demo user {DEMO_EMAIL} already exists — skipping.")
            return

        user = User(
            email=DEMO_EMAIL,
            full_name="Demo User",
            hashed_password=hash_password(DEMO_PASSWORD),
        )
        session.add(user)
        await session.flush()

        samples = [
            Project(owner_id=user.id, name="Website Redesign",
                    description="Revamp the marketing site.", status=ProjectStatus.ACTIVE),
            Project(owner_id=user.id, name="Mobile App",
                    description="iOS + Android client.", status=ProjectStatus.ACTIVE),
            Project(owner_id=user.id, name="Legacy Migration",
                    description="Old system sunset.", status=ProjectStatus.ARCHIVED),
        ]
        session.add_all(samples)
        await session.commit()
        print(f"Seeded demo user ({DEMO_EMAIL} / {DEMO_PASSWORD}) with {len(samples)} projects.")


if __name__ == "__main__":
    asyncio.run(seed())
