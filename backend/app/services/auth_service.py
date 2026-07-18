from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.config.settings import settings
from app.models.user import Role, User
from app.schemas.auth import AuthResponse, LoginRequest, RegisterRequest, TokenResponse, UserRead
from app.services.security import create_token, decode_token, hash_password, verify_password


class AuthService:
    def __init__(self, db: Session) -> None:
        self.db = db

    def register(self, payload: RegisterRequest) -> AuthResponse:
        existing = self.db.scalar(select(User).where(User.email == str(payload.email).lower()))
        if existing:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already registered")

        role = self._get_or_create_role(payload.role)
        user = User(
            full_name=payload.full_name,
            email=str(payload.email).lower(),
            hashed_password=hash_password(payload.password),
            roles=[role],
        )
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return self._build_auth_response(user, payload.remember_me if hasattr(payload, "remember_me") else False)

    def login(self, payload: LoginRequest) -> AuthResponse:
        user = self.db.scalar(select(User).where(User.email == str(payload.email).lower()))
        if not user or not verify_password(payload.password, user.hashed_password):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")
        if not user.is_active:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="User account is inactive")
        return self._build_auth_response(user, payload.remember_me)

    def refresh(self, refresh_token: str) -> TokenResponse:
        payload = decode_token(refresh_token, expected_type="refresh")
        email = str(payload["sub"])
        roles = list(payload.get("roles", []))
        return TokenResponse(
            access_token=create_token(email, settings.access_token_expire_minutes, "access", roles),
            refresh_token=create_token(email, settings.refresh_token_expire_minutes, "refresh", roles),
            expires_in_minutes=settings.access_token_expire_minutes,
        )

    def _get_or_create_role(self, name: str) -> Role:
        normalized = name.strip().lower() or "customer"
        role = self.db.scalar(select(Role).where(Role.name == normalized))
        if role:
            return role
        role = Role(name=normalized, description=f"{normalized.title()} role")
        self.db.add(role)
        self.db.flush()
        return role

    def _build_auth_response(self, user: User, remember_me: bool) -> AuthResponse:
        roles = [role.name for role in user.roles] or ["customer"]
        refresh_minutes = settings.refresh_token_expire_minutes * (4 if remember_me else 1)
        return AuthResponse(
            access_token=create_token(user.email, settings.access_token_expire_minutes, "access", roles),
            refresh_token=create_token(user.email, refresh_minutes, "refresh", roles),
            expires_in_minutes=settings.access_token_expire_minutes,
            user=UserRead(id=user.id, full_name=user.full_name, email=user.email, roles=roles),
        )
