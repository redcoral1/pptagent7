from pydantic import ConfigDict
from datetime import datetime
from typing import Any, Dict, List, Literal, Optional
from uuid import UUID

from pydantic import BaseModel, Field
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


class JobCreateRequest(BaseModel):
    """Presentation job creation request schema."""
    model_config = ConfigDict(from_attributes=True)
    topic: str = Field(..., min_length=1, max_length=500)
    objective: str = Field(..., min_length=1, max_length=10000)
    audience: str = Field(..., min_length=1, max_length=5000)
    intended_use: str = Field(..., min_length=1, max_length=5000)
    slide_count: Optional[int] = Field(None, ge=1, le=200)
    duration_minutes: Optional[int] = Field(None, ge=1, le=600)
    tone: Optional[str] = Field(None, max_length=100)
    language: str = Field("en", max_length=35)
    aspect_ratio: str = Field("16:9", max_length=20)
    output_format: Literal["pptx", "pptx_and_pdf"] = "pptx"
    constraints: Dict[str, Any] = Field(default_factory=dict)


class JobResponse(BaseModel):
    """Presentation job response schema."""
    id: Optional[UUID] = None
    topic: Optional[str] = None
    objective: Optional[str] = None
    audience: Optional[str] = None
    intended_use: Optional[str] = None
    slide_count: Optional[int] = None
    duration_minutes: Optional[int] = None
    tone: Optional[str] = None
    language: Optional[str] = None
    aspect_ratio: Optional[str] = None
    output_format: Optional[str] = None
    constraints: Dict[str, Any] = None
    status: Optional[str] = None
    progress_percent: Optional[int] = Field(None, ge=0, le=100)
    checkpoint: Optional[str] = None
    clarification_items: Optional[List[str]] = Field(default_factory=list)
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    model_config = {"from_attributes": True}

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class JobListResponse(BaseModel):
    """Paginated job list response schema."""
    model_config = ConfigDict(from_attributes=True)
    items: Optional[List[JobResponse]] = None
    total: Optional[int] = Field(None, ge=0)
    limit: Optional[int] = None
    offset: Optional[int] = None

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class SourceResponse(BaseModel):
    """Source file response schema."""
    id: Optional[UUID] = None
    presentation_job_id: Optional[UUID] = None
    original_filename: Optional[str] = None
    media_type: Optional[str] = None
    file_type: Optional[str] = None
    size_bytes: Optional[int] = None
    validation_status: Optional[str] = None
    malware_scan_status: Optional[str] = None
    extraction_status: Optional[str] = None
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class FactResponse(BaseModel):
    """Extracted fact response schema."""
    id: Optional[UUID] = None
    label: Optional[str] = None
    value: Dict[str, Any] = None
    unit: Optional[str] = None
    classification: Optional[str] = None
    confidence: Optional[float] = None
    review_status: Optional[str] = None
    conflict_group: Optional[UUID] = None
    warning: Optional[str] = None
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class FactListResponse(BaseModel):
    """Paginated fact list response schema."""
    model_config = ConfigDict(from_attributes=True)
    items: Optional[List[FactResponse]] = None
    total: Optional[int] = Field(None, ge=0)

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class TemplateProfileResponse(BaseModel):
    """Template profile response schema."""
    id: Optional[UUID] = None
    presentation_job_id: Optional[UUID] = None
    source_asset_id: Optional[UUID] = None
    profile_data: Dict[str, Any] = None
    preview_data: Dict[str, Any] = None
    analysis_status: Optional[str] = None
    warnings: List[Any] = Field(default_factory=list)
    confirmed_at: Optional[datetime] = None
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class SlideSpecResponse(BaseModel):
    """Slide specification response schema."""
    id: Optional[UUID] = None
    position: Optional[int] = None
    purpose: Optional[str] = None
    headline: Optional[str] = None
    key_takeaway: Optional[str] = None
    slide_content: Dict[str, Any] = None
    locked: Optional[bool] = None

    model_config = {"from_attributes": True}

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class StorylineResponse(BaseModel):
    """Storyline response schema."""
    id: Optional[UUID] = None
    presentation_job_id: Optional[UUID] = None
    version_number: Optional[int] = None
    thesis: Optional[str] = None
    sections: List[Any] = Field(default_factory=list)
    evidence_gaps: List[Any] = Field(default_factory=list)
    status: Optional[str] = None
    approved_at: Optional[datetime] = None
    created_at: Optional[datetime] = None
    slide_specs: Optional[List[SlideSpecResponse]] = Field(default_factory=list)

    model_config = {"from_attributes": True}

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class StorylineUpdateRequest(BaseModel):
    """Storyline update request schema."""
    model_config = ConfigDict(from_attributes=True)
    thesis: str = Field(..., min_length=1)
    sections: List[Any] = Field(default_factory=list)
    evidence_gaps: List[Any] = Field(default_factory=list)


class ApprovalRequest(BaseModel):
    """Approval request schema."""
    model_config = ConfigDict(from_attributes=True)
    accept_warnings: bool = False
    notes: Optional[str] = None


class ApprovalResponse(BaseModel):
    """Approval response schema."""
    model_config = ConfigDict(from_attributes=True)
    id: Optional[UUID] = None
    approval_status: Optional[str] = None
    approved_at: Optional[datetime] = None
    message: Optional[str] = None

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class QAResultResponse(BaseModel):
    """QA result response schema."""
    id: Optional[UUID] = None
    status: Optional[str] = None
    findings: List[Any] = Field(default_factory=list)
    summary: Dict[str, Any] = Field(default_factory=dict)
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class ArtifactResponse(BaseModel):
    """Presentation artifact response schema."""
    id: Optional[UUID] = None
    presentation_job_id: Optional[UUID] = None
    version_number: Optional[int] = None
    pptx_storage_key: Optional[str] = None
    pdf_storage_key: Optional[str] = None
    manifest: Dict[str, Any] = None
    change_summary: Optional[str] = None
    approval_status: Optional[str] = None
    approved_by: Optional[UUID] = None
    approved_at: Optional[datetime] = None
    created_at: Optional[datetime] = None
    qa_results: Optional[List[QAResultResponse]] = Field(default_factory=list)

    model_config = {"from_attributes": True}

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class ArtifactListResponse(BaseModel):
    """Artifact list response schema."""
    model_config = ConfigDict(from_attributes=True)
    items: Optional[List[ArtifactResponse]] = None
    total: Optional[int] = Field(None, ge=0)

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class ExportRequest(BaseModel):
    """Export request schema."""
    model_config = ConfigDict(from_attributes=True)
    format: Literal["pptx", "pdf", "pptx_and_pdf"] = "pptx"


class ExportResponse(BaseModel):
    """Export response schema."""
    model_config = ConfigDict(from_attributes=True)
    pptx_url: Optional[str] = None
    pdf_url: Optional[str] = None
    manifest: Dict[str, Any] = Field(default_factory=dict)
    message: Optional[str] = None

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class CapabilityUnavailableResponse(BaseModel):
    """Response when a capability is not configured."""
    model_config = ConfigDict(from_attributes=True)
    detail: str
    capability: str


class HealthResponse(BaseModel):
    """Health check response schema."""
    model_config = ConfigDict(from_attributes=True)
    status: Optional[Literal["ok"]] = None

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)
