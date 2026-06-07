from pydantic import EmailStr, Field

from app.core.base_schema import BaseSchema
from app.dependencies.constants import TOKEN_TYPE


class RegisterRequest(BaseSchema):
    email: EmailStr
    full_name: str = Field(min_length=1, max_length=120)
    password: str = Field(min_length=8, max_length=128)


class LoginRequest(BaseSchema):
    email: EmailStr
    password: str = Field(min_length=1, max_length=128)


class TokenResponse(BaseSchema):
    access_token: str
    token_type: str = TOKEN_TYPE
