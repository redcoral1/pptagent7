from datetime import datetime, timedelta
import logging
from typing import Any, Dict, List, Optional
from uuid import UUID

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

from app.models.presentation import (
    Fact,
    PresentationArtifact,
    PresentationJob,
    SlideSpec,
    SourceAsset,
    Storyline,
    ThemeProfile,
)

logger = logging.getLogger(__name__)


# Workflow status constants
STATUS_BRIEF_SUBMITTED = "brief_submitted"
STATUS_SOURCES_UPLOADING = "sources_uploading"
STATUS_SOURCES_PROCESSING = "sources_processing"
STATUS_FACTS_EXTRACTING = "facts_extracting"
STATUS_TEMPLATE_ANALYZING = "template_analyzing"
STATUS_STORYLINE_DRAFTING = "storyline_drafting"
STATUS_STORYLINE_REVIEW = "storyline_review"
STATUS_STORYLINE_APPROVED = "storyline_approved"
STATUS_GENERATING = "generating"
STATUS_QA_REVIEW = "qa_review"
STATUS_APPROVED = "approved"
STATUS_EXPORTING = "exporting"
STATUS_COMPLETED = "completed"
STATUS_FAILED = "failed"


# Valid status transitions
VALID_TRANSITIONS: Dict[str, List[str]] = {
    STATUS_BRIEF_SUBMITTED: [STATUS_SOURCES_UPLOADING],
    STATUS_SOURCES_UPLOADING: [STATUS_SOURCES_PROCESSING],
    STATUS_SOURCES_PROCESSING: [STATUS_FACTS_EXTRACTING, STATUS_TEMPLATE_ANALYZING],
    STATUS_FACTS_EXTRACTING: [STATUS_STORYLINE_DRAFTING],
    STATUS_TEMPLATE_ANALYZING: [STATUS_STORYLINE_DRAFTING],
    STATUS_STORYLINE_DRAFTING: [STATUS_STORYLINE_REVIEW],
    STATUS_STORYLINE_REVIEW: [STATUS_STORYLINE_APPROVED, STATUS_STORYLINE_DRAFTING],
    STATUS_STORYLINE_APPROVED: [STATUS_GENERATING],
    STATUS_GENERATING: [STATUS_QA_REVIEW],
    STATUS_QA_REVIEW: [STATUS_APPROVED, STATUS_GENERATING],
    STATUS_APPROVED: [STATUS_EXPORTING],
    STATUS_EXPORTING: [STATUS_COMPLETED],
}


def transition_status(job: PresentationJob, new_status: str, db: Session) -> bool:
    """Transition a job to a new status if valid.
    
    Returns True if transition was successful, False otherwise.
    """
    current_status = job.status
    
    # Allow transition to failed from any state
    if new_status == STATUS_FAILED:
        job.status = STATUS_FAILED
        job.updated_at = datetime.utcnow()
        db.commit()
        return True
    
    # Check if transition is valid
    valid_next = VALID_TRANSITIONS.get(current_status, [])
    if new_status not in valid_next:
        logger.warning(
            f"Invalid status transition: {current_status} -> {new_status} "
            f"(valid: {valid_next})"
        )
        return False
    
    job.status = new_status
    job.updated_at = datetime.utcnow()
    db.commit()
    return True


def update_progress(job: PresentationJob, percent: int, db: Session) -> None:
    """Update job progress percentage."""
    job.progress_percent = max(0, min(100, percent))
    job.updated_at = datetime.utcnow()
    db.commit()


def set_checkpoint(job: PresentationJob, checkpoint: str, db: Session) -> None:
    """Set a workflow checkpoint for recovery."""
    job.checkpoint = checkpoint
    job.updated_at = datetime.utcnow()
    db.commit()


def add_clarification_item(job: PresentationJob, item: str, db: Session) -> None:
    """Add a clarification item to the job."""
    items = job.clarification_items or []
    if item not in items:
        items.append(item)
        job.clarification_items = items
        job.updated_at = datetime.utcnow()
        db.commit()


def clear_clarification_items(job: PresentationJob, db: Session) -> None:
    """Clear all clarification items from the job."""
    job.clarification_items = []
    job.updated_at = datetime.utcnow()
    db.commit()


def get_latest_storyline(job: PresentationJob, db: Session) -> Optional[Storyline]:
    """Get the latest storyline version for a job."""
    return (
        db.query(Storyline)
        .filter(Storyline.presentation_job_id == job.id)
        .order_by(Storyline.version_number.desc())
        .first()
    )


def get_approved_storyline(job: PresentationJob, db: Session) -> Optional[Storyline]:
    """Get the approved storyline for a job."""
    return (
        db.query(Storyline)
        .filter(
            Storyline.presentation_job_id == job.id,
            Storyline.status == "approved"
        )
        .order_by(Storyline.version_number.desc())
        .first()
    )


def create_storyline_version(
    job: PresentationJob,
    thesis: str,
    sections: List[Any],
    evidence_gaps: List[Any],
    db: Session,
    status: str = "draft"
) -> Storyline:
    """Create a new storyline version for a job."""
    # Get the next version number
    latest = get_latest_storyline(job, db)
    version_number = (latest.version_number + 1) if latest else 1
    
    storyline = Storyline(
        presentation_job_id=job.id,
        version_number=version_number,
        thesis=thesis,
        sections=sections,
        evidence_gaps=evidence_gaps,
        status=status
    )
    db.add(storyline)
    db.flush()  # Get the ID
    
    # Mark previous storylines as superseded
    if latest:
        latest.status = "superseded"
    
    db.commit()
    return storyline


def approve_storyline(storyline: Storyline, db: Session) -> None:
    """Approve a storyline."""
    storyline.status = "approved"
    storyline.approved_at = datetime.utcnow()
    db.commit()


def get_latest_artifact(job: PresentationJob, db: Session) -> Optional[PresentationArtifact]:
    """Get the latest artifact version for a job."""
    return (
        db.query(PresentationArtifact)
        .filter(PresentationArtifact.presentation_job_id == job.id)
        .order_by(PresentationArtifact.version_number.desc())
        .first()
    )


def get_approved_artifact(job: PresentationJob, db: Session) -> Optional[PresentationArtifact]:
    """Get the approved artifact for a job."""
    return (
        db.query(PresentationArtifact)
        .filter(
            PresentationArtifact.presentation_job_id == job.id,
            PresentationArtifact.approval_status == "approved"
        )
        .order_by(PresentationArtifact.version_number.desc())
        .first()
    )


def create_artifact_version(
    job: PresentationJob,
    pptx_key: Optional[str],
    pdf_key: Optional[str],
    manifest: Dict[str, Any],
    change_summary: Optional[str],
    db: Session
) -> PresentationArtifact:
    """Create a new artifact version for a job."""
    latest = get_latest_artifact(job, db)
    version_number = (latest.version_number + 1) if latest else 1
    
    artifact = PresentationArtifact(
        presentation_job_id=job.id,
        version_number=version_number,
        pptx_storage_key=pptx_key,
        pdf_storage_key=pdf_key,
        manifest=manifest,
        change_summary=change_summary,
        approval_status="pending"
    )
    db.add(artifact)
    db.commit()
    return artifact


def approve_artifact(
    artifact: PresentationArtifact,
    user_id: UUID,
    accept_warnings: bool,
    db: Session
) -> bool:
    """Approve an artifact.
    
    Returns True if approved, False if blocked by critical findings.
    """
    # Check for critical QA findings
    from app.models.presentation import QAResult
    
    critical_findings = (
        db.query(QAResult)
        .filter(
            QAResult.presentation_artifact_id == artifact.id,
            QAResult.status == "blocked"
        )
        .count()
    )
    
    if critical_findings > 0 and not accept_warnings:
        return False
    
    artifact.approval_status = "approved"
    artifact.approved_by = user_id
    artifact.approved_at = datetime.utcnow()
    db.commit()
    return True


def get_job_facts(
    job: PresentationJob,
    db: Session,
    review_status: Optional[str] = None
) -> List[Fact]:
    """Get facts for a job, optionally filtered by review status."""
    query = db.query(Fact).filter(Fact.presentation_job_id == job.id)
    
    if review_status:
        query = query.filter(Fact.review_status == review_status)
    
    return query.order_by(Fact.created_at).all()


def get_job_sources(job: PresentationJob, db: Session) -> List[SourceAsset]:
    """Get all source assets for a job."""
    return (
        db.query(SourceAsset)
        .filter(SourceAsset.presentation_job_id == job.id)
        .order_by(SourceAsset.created_at)
        .all()
    )


def get_template_profile(job: PresentationJob, db: Session) -> Optional[ThemeProfile]:
    """Get the template profile for a job."""
    return (
        db.query(ThemeProfile)
        .filter(ThemeProfile.presentation_job_id == job.id)
        .first()
    )


def can_export(job: PresentationJob, db: Session) -> tuple[bool, str]:
    """Check if a job can be exported.
    
    Returns (can_export, reason).
    """
    if job.status not in [STATUS_APPROVED, STATUS_EXPORTING]:
        return False, "Job must be approved before export"
    
    artifact = get_approved_artifact(job, db)
    if not artifact:
        return False, "No approved artifact available for export"
    
    return True, ""
