import logging
from typing import List, Optional
from uuid import UUID, uuid4

from fastapi import APIRouter, Depends, HTTPException, Query, status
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

from sqlalchemy.orm import Session

from app.database import get_db
from app.models.presentation import PresentationJob, SourceAsset
from app.models.user import User
from app.schemas.presentation import (
    CapabilityUnavailableResponse,
    SourceResponse,
)
from app.security import get_current_user

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/jobs", tags=["Reviews"])


# Supported file types
SUPPORTED_FILE_TYPES = {
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document": "DOCX",
    "application/pdf": "PDF",
    "application/vnd.openxmlformats-officedocument.presentationml.presentation": "PPTX",
    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet": "XLSX",
    "text/plain": "TXT",
    "image/jpeg": "image",
    "image/png": "image",
    "image/gif": "image",
}

# Maximum file size (50 MB)
MAX_FILE_SIZE = 50 * 1024 * 1024


@router.post(
    "/{job_id}/sources",
    response_model=SourceResponse,
    status_code=status.HTTP_201_CREATED,
    responses={
        401: {"model": dict, "description": "Unauthorized"},
        404: {"model": dict, "description": "Job not found"},
        413: {"model": dict, "description": "File too large"},
        415: {"model": dict, "description": "Unsupported file type"}
    }
)
async def upload_source(
    job_id: UUID,
    file: bytes = None,
    purpose: str = Query("source", pattern="^(source|template)$"),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> SourceResponse:
    """Upload and register a source file.
    
    Note: This is a placeholder implementation. Actual file handling
    requires storage configuration.
    """
    from fastapi import UploadFile, File, Form
    
    # Verify job ownership
    job = db.query(PresentationJob).filter(
        PresentationJob.id == job_id,
        PresentationJob.owner_id == current_user.id
    ).first()
    
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found or not owned by the user"
        )
    
    # This endpoint requires multipart/form-data which needs special handling
    # For now, return a placeholder response
    raise HTTPException(
        status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
        detail="File upload capability is not configured"
    )


# Additional route for health check at /api/health
@router.get("/health", include_in_schema=False)
async def health_check_redirect():
    """Redirect health check to main endpoint."""
    from fastapi.responses import JSONResponse
    return JSONResponse(content={"status": "ok"})
