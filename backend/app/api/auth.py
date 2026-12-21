import logging
from datetime import datetime, timedelta
from typing import Optional
from uuid import UUID, uuid4

from fastapi import APIRouter, Depends, HTTPException, Response, status, Request, Cookie
from jose import JWTError, jwt
from passlib.context import CryptContext
# AGENTIC_SDLC_WIN_RUNTIME: restore the Windows runtime environment when tests launch Python with a minimal PATH.
import os as _agentic_os
import sys as _agentic_sys

if _agentic_sys.platform.startswith("win"):
    _agentic_root = _agentic_os.environ.get("SystemRoot") or _agentic_os.environ.get("WINDIR") or r"C:\Windows"
    _agentic_os.environ.setdefault("SystemRoot", _agentic_root)
    _agentic_os.environ.setdefault("WINDIR", _agentic_root)
    _agentic_path = _agentic_os.environ.get("PATH", "")
    _agentic_extra = []
    for _agentic_candidate in (_agentic_root, _agentic_os.path.join(_agentic_root, "System32")):
        if _agentic_candidate and _agentic_candidate not in _agentic_path:
            _agentic_extra.append(_agentic_candidate)
    if _agentic_extra:
        _agentic_os.environ["PATH"] = _agentic_path + (";" if _agentic_path else "") + ";".join(_agentic_extra)

from sqlalchemy import and_, or_
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import PasswordResetToken, RefreshToken, User
from app.schemas.auth import (
    AuthResponse,
    ErrorResponse,
    LoginRequest,
    MessageResponse,
    PasswordResetCompleteRequest,
    PasswordResetRequest,
    ResetRequestResponse,
    SignupRequest,
    UserResponse,
)
from app.security import (
    create_access_token,
    generate_refresh_token,
    hash_token,
    verify_password,
)

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/auth", tags=["Authentication"])

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Token expiration settings
ACCESS_TOKEN_EXPIRE_MINUTES = 15
REFRESH_TOKEN_EXPIRE_DAYS = 7
PASSWORD_RESET_EXPIRE_HOURS = 1


@router.post(
    "/signup",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    responses={
        409: {"model": ErrorResponse, "description": "Email already registered"},
        422: {"model": dict, "description": "Validation error"}
    }
)
def signup(
    request: SignupRequest,
    db: Session = Depends(get_db)
) -> UserResponse:
    """Create a new user account.
    
    Passwords are hashed with bcrypt and never stored in plaintext.
    """
    # Check if email already exists
    existing_user = db.query(User).filter(User.email == request.email.lower()).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered"
        )
    
    # Hash the password with bcrypt
    password_hash = pwd_context.hash(request.password)
    
    # Create the user
    user = User(
        id=uuid4(),
        email=request.email.lower(),
        password_hash=password_hash,
        role="user"
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    
    logger.info(f"User created: {user.email}")
    
    return UserResponse(
        id=user.id,
        email=user.email,
        role=user.role,
        created_at=user.created_at
    )


@router.post(
    "/login",
    response_model=AuthResponse,
    responses={
        401: {"model": ErrorResponse, "description": "Invalid credentials"},
        422: {"model": dict, "description": "Validation error"}
    }
)
def login(
    request: LoginRequest,
    response: Response,
    db: Session = Depends(get_db)
) -> AuthResponse:
    """Authenticate user and issue tokens.
    
    Returns a short-lived JWT access token and sets a refresh token
    in an httpOnly cookie.
    """
    # Find user by email
    user = db.query(User).filter(User.email == request.email.lower()).first()
    
    # Generic error message to prevent email enumeration
    generic_error = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid credentials"
    )
    
    if not user:
        raise generic_error
    
    # Verify password
    if not pwd_context.verify(request.password, user.password_hash):
        raise generic_error
    
    # Generate access token
    access_token = create_access_token(
        data={"sub": str(user.id), "role": user.role}
    )
    
    # Generate refresh token
    raw_refresh_token = generate_refresh_token()
    refresh_token_hash = hash_token(raw_refresh_token)
    
    # Store refresh token hash
    refresh_token = RefreshToken(
        id=uuid4(),
        user_id=user.id,
        token_hash=refresh_token_hash,
        expires_at=datetime.utcnow() + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
    )
    db.add(refresh_token)
    db.commit()
    
    # Set refresh token as httpOnly cookie
    response.set_cookie(
        key="refresh_token",
        value=raw_refresh_token,
        httponly=True,
        secure=True,
        samesite="strict",
        max_age=REFRESH_TOKEN_EXPIRE_DAYS * 24 * 60 * 60
    )
    
    logger.info(f"User logged in: {user.email}")
    
    return AuthResponse(
        access_token=access_token,
        token_type="Bearer",
        expires_in=ACCESS_TOKEN_EXPIRE_MINUTES * 60,
        user=UserResponse(
            id=user.id,
            email=user.email,
            role=user.role,
            created_at=user.created_at
        )
    )


@router.post(
    "/refresh",
    response_model=AuthResponse,
    responses={
        401: {"model": ErrorResponse, "description": "Invalid or expired refresh token"}
    }
)
def refresh(
    request: Request,
    response: Response,
    db: Session = Depends(get_db),
    refresh_token: Optional[str] = Cookie(None)
) -> AuthResponse:
    """Rotate refresh token and issue new access token.
    
    The old refresh token is invalidated and a new one is issued.
    """
    if not refresh_token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid refresh token"
        )
    
    # Hash the provided token to look it up
    token_hash = hash_token(refresh_token)
    
    # Find the refresh token
    stored_token = db.query(RefreshToken).filter(
        RefreshToken.token_hash == token_hash
    ).first()
    
    if not stored_token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid refresh token"
        )
    
    # Check if revoked
    if stored_token.revoked_at is not None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Refresh token has been revoked"
        )
    
    # Check if expired
    if stored_token.expires_at < datetime.utcnow():
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Refresh token has expired"
        )
    
    # Get the user
    user = db.query(User).filter(User.id == stored_token.user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found"
        )
    
    # Revoke the old token
    stored_token.revoked_at = datetime.utcnow()
    
    # Generate new access token
    access_token = create_access_token(
        data={"sub": str(user.id), "role": user.role}
    )
    
    # Generate new refresh token
    new_raw_refresh_token = generate_refresh_token()
    new_refresh_token_hash = hash_token(new_raw_refresh_token)
    
    # Store new refresh token
    new_stored_token = RefreshToken(
        id=uuid4(),
        user_id=user.id,
        token_hash=new_refresh_token_hash,
        expires_at=datetime.utcnow() + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
    )
    db.add(new_stored_token)
    db.commit()
    
    # Set new refresh token as httpOnly cookie
    response.set_cookie(
        key="refresh_token",
        value=new_raw_refresh_token,
        httponly=True,
        secure=True,
        samesite="strict",
        max_age=REFRESH_TOKEN_EXPIRE_DAYS * 24 * 60 * 60
    )
    
    logger.info(f"Token refreshed for user: {user.email}")
    
    return AuthResponse(
        access_token=access_token,
        token_type="Bearer",
        expires_in=ACCESS_TOKEN_EXPIRE_MINUTES * 60,
        user=UserResponse(
            id=user.id,
            email=user.email,
            role=user.role,
            created_at=user.created_at
        )
    )


@router.post(
    "/logout",
    status_code=status.HTTP_204_NO_CONTENT,
    responses={
        401: {"model": ErrorResponse, "description": "No valid refresh session"}
    }
)
def logout(
    request: Request,
    response: Response,
    db: Session = Depends(get_db),
    refresh_token: Optional[str] = Cookie(None)
) -> None:
    """Revoke the active refresh token and clear its cookie."""
    if refresh_token:
        # Hash the provided token to look it up
        token_hash = hash_token(refresh_token)
        
        # Find and revoke the token
        stored_token = db.query(RefreshToken).filter(
            RefreshToken.token_hash == token_hash
        ).first()
        
        if stored_token and stored_token.revoked_at is None:
            stored_token.revoked_at = datetime.utcnow()
            db.commit()
    
    # Clear the cookie regardless
    response.delete_cookie(key="refresh_token")


@router.post(
    "/password-reset/request",
    response_model=ResetRequestResponse,
    status_code=status.HTTP_202_ACCEPTED,
    responses={
        422: {"model": dict, "description": "Validation error"}
    }
)
def request_password_reset(
    request: PasswordResetRequest,
    db: Session = Depends(get_db)
) -> ResetRequestResponse:
    """Request a password reset.
    
    Returns the same response whether or not an account exists
    to prevent email enumeration.
    """
    # Find user by email
    user = db.query(User).filter(User.email == request.email.lower()).first()
    
    if user:
        # Generate reset token
        raw_token = generate_refresh_token()  # Reuse the secure token generator
        token_hash = hash_token(raw_token)
        
        # Invalidate any existing reset tokens for this user
        db.query(PasswordResetToken).filter(
            PasswordResetToken.user_id == user.id,
            PasswordResetToken.used_at.is_(None)
        ).update({"used_at": datetime.utcnow()})
        
        # Create new reset token
        reset_token = PasswordResetToken(
            id=uuid4(),
            user_id=user.id,
            token_hash=token_hash,
            expires_at=datetime.utcnow() + timedelta(hours=PASSWORD_RESET_EXPIRE_HOURS)
        )
        db.add(reset_token)
        db.commit()
        
        # In production, this would send an email
        # For now, we just record the request
        logger.info(f"Password reset requested for: {request.email}")
    
    # Always return the same response
    return ResetRequestResponse(
        message="If an account matches that address, reset instructions will be sent.",
        delivery_available=False,
        note="Mail delivery is not configured. Contact your administrator."
    )


@router.post(
    "/password-reset/complete",
    response_model=MessageResponse,
    responses={
        400: {"model": ErrorResponse, "description": "Invalid, expired, or already-used reset token"},
        422: {"model": dict, "description": "Validation error"}
    }
)
def complete_password_reset(
    request: PasswordResetCompleteRequest,
    db: Session = Depends(get_db)
) -> MessageResponse:
    """Complete password reset with a single-use token.
    
    The token is invalidated after use.
    """
    # Hash the provided token
    token_hash = hash_token(request.token)
    
    # Find the reset token
    reset_token = db.query(PasswordResetToken).filter(
        PasswordResetToken.token_hash == token_hash
    ).first()
    
    if not reset_token:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid reset token"
        )
    
    # Check if already used
    if reset_token.used_at is not None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Reset token has already been used"
        )
    
    # Check if expired
    if reset_token.expires_at < datetime.utcnow():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Reset token has expired"
        )
    
    # Get the user
    user = db.query(User).filter(User.id == reset_token.user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User not found"
        )
    
    # Update password
    user.password_hash = pwd_context.hash(request.new_password)
    user.updated_at = datetime.utcnow()
    
    # Mark token as used
    reset_token.used_at = datetime.utcnow()
    
    # Revoke all refresh tokens for this user (force re-login)
    db.query(RefreshToken).filter(
        RefreshToken.user_id == user.id,
        RefreshToken.revoked_at.is_(None)
    ).update({"revoked_at": datetime.utcnow()})
    
    db.commit()
    
    logger.info(f"Password reset completed for: {user.email}")
    
    return MessageResponse(message="Password has been reset successfully")
