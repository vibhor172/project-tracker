"""Auth service — wraps token signing (external-ish crypto logic)."""
from app.core.base_service import BaseService
from app.dependencies.security import create_access_token, verify_password


class AuthService(BaseService):
    def verify_password(self, plain: str, hashed: str) -> bool:
        return verify_password(plain, hashed)

    def issue_access_token(self, user_id: int) -> str:
        return create_access_token(subject=str(user_id))
