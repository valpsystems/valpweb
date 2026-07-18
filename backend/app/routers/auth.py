from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.auth import AuthResponse, ForgotPasswordRequest, LoginRequest, RefreshRequest, RegisterRequest, TokenResponse
from app.services.auth_service import AuthService

router = APIRouter(prefix="/api/v1/auth", tags=["auth"])


@router.post("/register", response_model=AuthResponse, status_code=status.HTTP_201_CREATED)
def register(payload: RegisterRequest, db: Session = Depends(get_db)) -> AuthResponse:
    return AuthService(db).register(payload)


@router.post("/login", response_model=AuthResponse)
def login(payload: LoginRequest, db: Session = Depends(get_db)) -> AuthResponse:
    return AuthService(db).login(payload)


@router.post("/refresh", response_model=TokenResponse)
def refresh(payload: RefreshRequest, db: Session = Depends(get_db)) -> TokenResponse:
    return AuthService(db).refresh(payload.refresh_token)


@router.post("/forgot-password")
def forgot_password(payload: ForgotPasswordRequest) -> dict[str, str | bool]:
    return {
        "success": True,
        "message": "If the email exists, a password reset workflow will be triggered.",
        "email": str(payload.email),
    }


@router.post("/verify-email")
def verify_email_placeholder() -> dict[str, str | bool]:
    return {"success": True, "message": "Email verification provider integration is pending."}
