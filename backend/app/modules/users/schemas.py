from datetime import datetime

from pydantic import EmailStr, Field

from app.core.base_schema import BaseSchema


class UserCreate(BaseSchema):
    email: EmailStr
    full_name: str = Field(min_length=1, max_length=120)
    hashed_password: str


class UserUpdate(BaseSchema):
    full_name: str | None = Field(default=None, min_length=1, max_length=120)
    avatar_url: str | None = None


class UserOut(BaseSchema):
    id: int
    email: EmailStr
    full_name: str
    avatar_url: str | None = None
    created_at: datetime
    updated_at: datetime


class UserContext(BaseSchema):
    """Lightweight authenticated-user identity passed across layers."""

    id: int
    email: EmailStr
