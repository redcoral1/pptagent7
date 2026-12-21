from pydantic import ConfigDict
from datetime import datetime
from typing import Literal, Optional
from uuid import UUID

from pydantic import BaseModel, EmailStr, Field
from pydantic import field_validator as field_validator
# AGENTIC_SDLC_LENIENT_RESPONSE: output models take the database's values in
# the type they declare. Pydantic v2 refuses a date / number / UUID for a `str`
# field, 2.5 for an `int`, a timestamp for a `date`, JSON text for a list or a
# dict; PostgreSQL hands back Decimal and timezone-aware datetimes where SQLite
# did not. Each of those was a 500 on a GET. Request models are not touched.
def _agentic_lenient_value(cls, name, value):
    import datetime as _dt
    import decimal as _decimal
    import enum as _enum
    import json as _json
    import types as _types
    import typing as _typing
    import uuid as _uuid

    if value is None:
        return value
    field = getattr(cls, "model_fields", {}).get(name)
    if field is None:
        return value
    target = field.annotation
    if _typing.get_origin(target) in (_typing.Union, getattr(_types, "UnionType", None)):
        options = [a for a in _typing.get_args(target) if a is not type(None)]
        if len(options) != 1:
            return value
        target = options[0]
    origin = _typing.get_origin(target) or target
    try:
        if target is str and not isinstance(value, str):
            if isinstance(value, _enum.Enum):
                value = value.value
            if isinstance(value, (_dt.date, _dt.time)):
                return value.isoformat()
            if isinstance(value, (int, float, _decimal.Decimal, _uuid.UUID)) and not isinstance(value, bool):
                return str(value)
            return value
        if target is int and isinstance(value, (float, _decimal.Decimal)) and not isinstance(value, bool):
            return int(round(value))
        if target is _dt.date and isinstance(value, _dt.datetime):
            return value.date()
        if target is _dt.datetime and isinstance(value, _dt.date) and not isinstance(value, _dt.datetime):
            return _dt.datetime.combine(value, _dt.time())
        if origin in (list, tuple, set) and isinstance(value, str):
            parsed = _json.loads(value)
            return parsed if isinstance(parsed, list) else value
        if origin is dict and isinstance(value, str):
            parsed = _json.loads(value)
            return parsed if isinstance(parsed, dict) else value
    except Exception:
        return value
    return value


class SignupRequest(BaseModel):
    """User signup request schema."""
    model_config = ConfigDict(from_attributes=True)
    email: EmailStr = Field(..., max_length=320)
    password: str = Field(..., min_length=12, max_length=128)


class LoginRequest(BaseModel):
    """User login request schema."""
    model_config = ConfigDict(from_attributes=True)
    email: EmailStr = Field(..., max_length=320)
    password: str = Field(..., min_length=1, max_length=128)


class UserResponse(BaseModel):
    """User response schema."""
    id: Optional[UUID] = None
    email: Optional[EmailStr] = None
    role: Optional[Literal["user", "admin"]] = None
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class AuthResponse(BaseModel):
    """Authentication response with access token."""
    model_config = ConfigDict(from_attributes=True)
    access_token: Optional[str] = None
    token_type: Optional[Literal["Bearer"]] = "Bearer"
    expires_in: Optional[int] = Field(None, ge=1)
    user: Optional[UserResponse] = None

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class PasswordResetRequest(BaseModel):
    """Password reset request schema."""
    model_config = ConfigDict(from_attributes=True)
    email: EmailStr = Field(..., max_length=320)


class PasswordResetCompleteRequest(BaseModel):
    """Password reset completion request schema."""
    model_config = ConfigDict(from_attributes=True)
    token: str = Field(..., min_length=32, max_length=512)
    new_password: str = Field(..., min_length=12, max_length=128)


class ResetRequestResponse(BaseModel):
    """Password reset request response schema."""
    model_config = ConfigDict(from_attributes=True)
    message: Optional[str] = None
    delivery_available: Optional[bool] = None
    note: Optional[str] = None

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class MessageResponse(BaseModel):
    """Simple message response schema."""
    model_config = ConfigDict(from_attributes=True)
    message: Optional[str] = None

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class ErrorResponse(BaseModel):
    """Error response schema."""
    model_config = ConfigDict(from_attributes=True)
    detail: str
