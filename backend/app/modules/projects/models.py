from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.base_model import Base, TimestampMixin
from app.dependencies.constants import ProjectStatus, TableName

if TYPE_CHECKING:
    from app.modules.users.models import User


class Project(Base, TimestampMixin):
    __tablename__ = TableName.PROJECTS

    owner_id: Mapped[int] = mapped_column(
        ForeignKey(f"{TableName.USERS}.id", ondelete="CASCADE"), index=True, nullable=False
    )
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    status: Mapped[ProjectStatus] = mapped_column(default=ProjectStatus.ACTIVE, nullable=False)

    owner: Mapped["User"] = relationship(back_populates="projects")
