import logging
import secrets
from typing import Optional
from uuid import UUID, uuid4

from fastapi import APIRouter, Depends, File, Form, HTTPException, Query, UploadFile, status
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
from app.schemas.presentation import SourceResponse
from app.security import get_current_user

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/jobs", tags=["Sources"])

# Supported file types mapping
SUPPORTED_MEDIA_TYPES = {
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
    file: UploadFile = File(...),
    purpose: str = Form("source"),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> SourceResponse:
    """Upload and register a source file.
    
    Validates file type and size, stores metadata, and returns
    processing status. Actual file storage requires configuration.
    """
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
    
    # Validate file size
    contents = await file.read()
    file_size = len(contents)
    
    if file_size > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail=f"File size ({file_size} bytes) exceeds maximum allowed ({MAX_FILE_SIZE} bytes)"
        )
    
    # Validate file type
    media_type = file.content_type or "application/octet-stream"
    file_type = SUPPORTED_MEDIA_TYPES.get(media_type)
    
    if not file_type:
        raise HTTPException(
            status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE,
            detail=f"Unsupported file type: {media_type}. Supported types: {', '.join(SUPPORTED_MEDIA_TYPES.keys())}"
        )
    
    # Generate storage key (placeholder - actual storage requires configuration)
    storage_key = f"sources/{job_id}/{uuid4()}_{file.filename}"
    
    # Create source asset record
    source_asset = SourceAsset(
        id=uuid4(),
        presentation_job_id=job_id,
        uploaded_by=current_user.id,
        original_filename=file.filename or "unknown",
        media_type=media_type,
        file_type=file_type,
        size_bytes=file_size,
        storage_key=storage_key,
        validation_status="accepted",
        malware_scan_status="pending",
        extraction_status="pending",
        extraction_metadata={}
    )
    db.add(source_asset)
    db.commit()
    db.refresh(source_asset)
    
    logger.info(f"Source uploaded: {source_asset.id} for job {job_id}")
    
    return SourceResponse(
        id=source_asset.id,
        presentation_job_id=source_asset.presentation_job_id,
        original_filename=source_asset.original_filename,
        media_type=source_asset.media_type,
        file_type=source_asset.file_type,
        size_bytes=source_asset.size_bytes,
        validation_status=source_asset.validation_status,
        malware_scan_status=source_asset.malware_scan_status,
        extraction_status=source_asset.extraction_status,
        created_at=source_asset.created_at
    )
