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

from sqlalchemy import and_, or_
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.presentation import PresentationJob
from app.models.user import User
from app.schemas.presentation import (
    ApprovalRequest,
    ApprovalResponse,
    ArtifactListResponse,
    ArtifactResponse,
    ExportRequest,
    ExportResponse,
    FactListResponse,
    FactResponse,
    HealthResponse,
    JobCreateRequest,
    JobListResponse,
    JobResponse,
    StorylineResponse,
    StorylineUpdateRequest,
    TemplateProfileResponse,
)
from app.security import get_current_user

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/jobs", tags=["Presentation Jobs"])


@router.get("/health", response_model=HealthResponse)
def health_check() -> HealthResponse:
    """Check application health."""
    return HealthResponse(status="ok")


@router.post(
    "",
    response_model=JobResponse,
    status_code=status.HTTP_201_CREATED,
    responses={
        401: {"model": dict, "description": "Unauthorized"},
        422: {"model": dict, "description": "Validation error"}
    }
)
def create_job(
    request: JobCreateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> JobResponse:
    """Create a presentation job from a brief."""
    job = PresentationJob(
        id=uuid4(),
        owner_id=current_user.id,
        topic=request.topic,
        objective=request.objective,
        audience=request.audience,
        intended_use=request.intended_use,
        slide_count=request.slide_count,
        duration_minutes=request.duration_minutes,
        tone=request.tone,
        language=request.language,
        aspect_ratio=request.aspect_ratio,
        output_format=request.output_format,
        constraints=request.constraints,
        status="brief_submitted",
        progress_percent=0,
        clarification_items=[]
    )
    db.add(job)
    db.commit()
    db.refresh(job)
    
    logger.info(f"Job created: {job.id} by user {current_user.id}")
    
    return JobResponse(
        id=job.id,
        topic=job.topic,
        objective=job.objective,
        audience=job.audience,
        intended_use=job.intended_use,
        slide_count=job.slide_count,
        duration_minutes=job.duration_minutes,
        tone=job.tone,
        language=job.language,
        aspect_ratio=job.aspect_ratio,
        output_format=job.output_format,
        constraints=job.constraints or {},
        status=job.status,
        progress_percent=job.progress_percent,
        checkpoint=job.checkpoint,
        clarification_items=job.clarification_items or [],
        created_at=job.created_at,
        updated_at=job.updated_at
    )


@router.get(
    "",
    response_model=JobListResponse,
    responses={
        401: {"model": dict, "description": "Unauthorized"}
    }
)
def list_jobs(
    status_filter: Optional[str] = Query(None, alias="status", max_length=40),
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> JobListResponse:
    """List the authenticated user's presentation jobs."""
    query = db.query(PresentationJob).filter(
        PresentationJob.owner_id == current_user.id
    )
    
    if status_filter:
        query = query.filter(PresentationJob.status == status_filter)
    
    total = query.count()
    jobs = query.order_by(PresentationJob.created_at.desc()).offset(offset).limit(limit).all()
    
    return JobListResponse(
        items=[
            JobResponse(
                id=job.id,
                topic=job.topic,
                objective=job.objective,
                audience=job.audience,
                intended_use=job.intended_use,
                slide_count=job.slide_count,
                duration_minutes=job.duration_minutes,
                tone=job.tone,
                language=job.language,
                aspect_ratio=job.aspect_ratio,
                output_format=job.output_format,
                constraints=job.constraints or {},
                status=job.status,
                progress_percent=job.progress_percent,
                checkpoint=job.checkpoint,
                clarification_items=job.clarification_items or [],
                created_at=job.created_at,
                updated_at=job.updated_at
            )
            for job in jobs
        ],
        total=total,
        limit=limit,
        offset=offset
    )


@router.get(
    "/{job_id}",
    response_model=JobResponse,
    responses={
        401: {"model": dict, "description": "Unauthorized"},
        404: {"model": dict, "description": "Job not found"}
    }
)
def get_job(
    job_id: UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> JobResponse:
    """Get a job and its current workflow state."""
    job = db.query(PresentationJob).filter(
        PresentationJob.id == job_id,
        PresentationJob.owner_id == current_user.id
    ).first()
    
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found or not accessible"
        )
    
    return JobResponse(
        id=job.id,
        topic=job.topic,
        objective=job.objective,
        audience=job.audience,
        intended_use=job.intended_use,
        slide_count=job.slide_count,
        duration_minutes=job.duration_minutes,
        tone=job.tone,
        language=job.language,
        aspect_ratio=job.aspect_ratio,
        output_format=job.output_format,
        constraints=job.constraints or {},
        status=job.status,
        progress_percent=job.progress_percent,
        checkpoint=job.checkpoint,
        clarification_items=job.clarification_items or [],
        created_at=job.created_at,
        updated_at=job.updated_at
    )


@router.get(
    "/{job_id}/facts",
    response_model=FactListResponse,
    responses={
        401: {"model": dict, "description": "Unauthorized"},
        404: {"model": dict, "description": "Job not found"}
    }
)
def get_job_facts(
    job_id: UUID,
    review_status: Optional[str] = Query(None, max_length=30),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> FactListResponse:
    """Review extracted facts and provenance."""
    # Verify job ownership
    job = db.query(PresentationJob).filter(
        PresentationJob.id == job_id,
        PresentationJob.owner_id == current_user.id
    ).first()
    
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found or not accessible"
        )
    
    from app.models.presentation import Fact
    
    query = db.query(Fact).filter(Fact.presentation_job_id == job_id)
    
    if review_status:
        query = query.filter(Fact.review_status == review_status)
    
    facts = query.order_by(Fact.created_at).all()
    
    return FactListResponse(
        items=[
            FactResponse(
                id=fact.id,
                label=fact.label,
                value=fact.value or {},
                unit=fact.unit,
                classification=fact.classification,
                confidence=float(fact.confidence) if fact.confidence is not None else None,
                review_status=fact.review_status,
                conflict_group=fact.conflict_group,
                warning=fact.warning,
                created_at=fact.created_at
            )
            for fact in facts
        ],
        total=len(facts)
    )


@router.get(
    "/{job_id}/template-profile",
    response_model=TemplateProfileResponse,
    responses={
        401: {"model": dict, "description": "Unauthorized"},
        404: {"model": dict, "description": "Profile not found"}
    }
)
def get_template_profile(
    job_id: UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> TemplateProfileResponse:
    """Retrieve the template profile and warnings."""
    # Verify job ownership
    job = db.query(PresentationJob).filter(
        PresentationJob.id == job_id,
        PresentationJob.owner_id == current_user.id
    ).first()
    
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found or not accessible"
        )
    
    from app.models.presentation import ThemeProfile
    
    profile = db.query(ThemeProfile).filter(
        ThemeProfile.presentation_job_id == job_id
    ).first()
    
    if not profile:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Template profile not found"
        )
    
    return TemplateProfileResponse(
        id=profile.id,
        presentation_job_id=profile.presentation_job_id,
        source_asset_id=profile.source_asset_id,
        profile_data=profile.profile_data or {},
        preview_data=profile.preview_data or {},
        analysis_status=profile.analysis_status,
        warnings=profile.warnings or [],
        confirmed_at=profile.confirmed_at,
        created_at=profile.created_at
    )


@router.get(
    "/{job_id}/storyline",
    response_model=StorylineResponse,
    responses={
        401: {"model": dict, "description": "Unauthorized"},
        404: {"model": dict, "description": "Storyline not found"}
    }
)
def get_storyline(
    job_id: UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> StorylineResponse:
    """Retrieve the current storyline and ordered slide outline."""
    # Verify job ownership
    job = db.query(PresentationJob).filter(
        PresentationJob.id == job_id,
        PresentationJob.owner_id == current_user.id
    ).first()
    
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found or not accessible"
        )
    
    from app.models.presentation import SlideSpec, Storyline
    
    storyline = db.query(Storyline).filter(
        Storyline.presentation_job_id == job_id
    ).order_by(Storyline.version_number.desc()).first()
    
    if not storyline:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Storyline not found"
        )
    
    # Get slide specs
    slide_specs = db.query(SlideSpec).filter(
        SlideSpec.storyline_id == storyline.id
    ).order_by(SlideSpec.position).all()
    
    from app.schemas.presentation import SlideSpecResponse
    
    return StorylineResponse(
        id=storyline.id,
        presentation_job_id=storyline.presentation_job_id,
        version_number=storyline.version_number,
        thesis=storyline.thesis,
        sections=storyline.sections or [],
        evidence_gaps=storyline.evidence_gaps or [],
        status=storyline.status,
        approved_at=storyline.approved_at,
        created_at=storyline.created_at,
        slide_specs=[
            SlideSpecResponse(
                id=spec.id,
                position=spec.position,
                purpose=spec.purpose,
                headline=spec.headline,
                key_takeaway=spec.key_takeaway,
                slide_content=spec.slide_content or {},
                locked=spec.locked
            )
            for spec in slide_specs
        ]
    )


@router.put(
    "/{job_id}/storyline",
    response_model=StorylineResponse,
    responses={
        401: {"model": dict, "description": "Unauthorized"},
        404: {"model": dict, "description": "Job not found"},
        422: {"model": dict, "description": "Validation error"}
    }
)
def update_storyline(
    job_id: UUID,
    request: StorylineUpdateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> StorylineResponse:
    """Save user-edited storyline and slide order."""
    # Verify job ownership
    job = db.query(PresentationJob).filter(
        PresentationJob.id == job_id,
        PresentationJob.owner_id == current_user.id
    ).first()
    
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found or not accessible"
        )
    
    from app.models.presentation import Storyline
    from app.services.workflow import create_storyline_version
    
    # Create new storyline version
    storyline = create_storyline_version(
        job=job,
        thesis=request.thesis,
        sections=request.sections,
        evidence_gaps=request.evidence_gaps,
        db=db,
        status="draft"
    )
    
    from app.schemas.presentation import SlideSpecResponse
    
    return StorylineResponse(
        id=storyline.id,
        presentation_job_id=storyline.presentation_job_id,
        version_number=storyline.version_number,
        thesis=storyline.thesis,
        sections=storyline.sections or [],
        evidence_gaps=storyline.evidence_gaps or [],
        status=storyline.status,
        approved_at=storyline.approved_at,
        created_at=storyline.created_at,
        slide_specs=[]
    )


@router.post(
    "/{job_id}/approve",
    response_model=ApprovalResponse,
    responses={
        401: {"model": dict, "description": "Unauthorized"},
        404: {"model": dict, "description": "Job not found"},
        409: {"model": dict, "description": "Critical QA findings prevent approval"}
    }
)
def approve_job(
    job_id: UUID,
    request: ApprovalRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> ApprovalResponse:
    """Record approval or explicit acceptance of warnings."""
    # Verify job ownership
    job = db.query(PresentationJob).filter(
        PresentationJob.id == job_id,
        PresentationJob.owner_id == current_user.id
    ).first()
    
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found or not accessible"
        )
    
    from app.models.presentation import PresentationArtifact
    from app.services.workflow import approve_artifact, get_latest_artifact
    
    # Get latest artifact
    artifact = get_latest_artifact(job, db)
    if not artifact:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No artifact available for approval"
        )
    
    # Try to approve
    success = approve_artifact(
        artifact=artifact,
        user_id=current_user.id,
        accept_warnings=request.accept_warnings,
        db=db
    )
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Critical QA findings prevent approval"
        )
    
    return ApprovalResponse(
        id=artifact.id,
        approval_status=artifact.approval_status,
        approved_at=artifact.approved_at,
        message="Artifact approved successfully"
    )


@router.get(
    "/{job_id}/artifacts",
    response_model=ArtifactListResponse,
    responses={
        401: {"model": dict, "description": "Unauthorized"},
        404: {"model": dict, "description": "Job not found"}
    }
)
def list_artifacts(
    job_id: UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> ArtifactListResponse:
    """List artifact versions and QA summaries."""
    # Verify job ownership
    job = db.query(PresentationJob).filter(
        PresentationJob.id == job_id,
        PresentationJob.owner_id == current_user.id
    ).first()
    
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found or not accessible"
        )
    
    from app.models.presentation import PresentationArtifact
    
    artifacts = db.query(PresentationArtifact).filter(
        PresentationArtifact.presentation_job_id == job_id
    ).order_by(PresentationArtifact.version_number.desc()).all()
    
    from app.schemas.presentation import QAResultResponse
    
    return ArtifactListResponse(
        items=[
            ArtifactResponse(
                id=artifact.id,
                presentation_job_id=artifact.presentation_job_id,
                version_number=artifact.version_number,
                pptx_storage_key=artifact.pptx_storage_key,
                pdf_storage_key=artifact.pdf_storage_key,
                manifest=artifact.manifest or {},
                change_summary=artifact.change_summary,
                approval_status=artifact.approval_status,
                approved_by=artifact.approved_by,
                approved_at=artifact.approved_at,
                created_at=artifact.created_at,
                qa_results=[
                    QAResultResponse(
                        id=qa.id,
                        status=qa.status,
                        findings=qa.findings or [],
                        summary=qa.summary or {},
                        created_at=qa.created_at
                    )
                    for qa in artifact.qa_results
                ]
            )
            for artifact in artifacts
        ],
        total=len(artifacts)
    )


@router.post(
    "/{job_id}/export",
    response_model=ExportResponse,
    responses={
        401: {"model": dict, "description": "Unauthorized"},
        404: {"model": dict, "description": "Job not found"},
        409: {"model": dict, "description": "Approval required"},
        503: {"model": dict, "description": "Renderer not configured"}
    }
)
def export_job(
    job_id: UUID,
    request: ExportRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> ExportResponse:
    """Request approved artifact export."""
    # Verify job ownership
    job = db.query(PresentationJob).filter(
        PresentationJob.id == job_id,
        PresentationJob.owner_id == current_user.id
    ).first()
    
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found or not accessible"
        )
    
    from app.services.workflow import can_export, get_approved_artifact
    
    # Check if export is possible
    can_export_job, reason = can_export(job, db)
    if not can_export_job:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=reason
        )
    
    # Get approved artifact
    artifact = get_approved_artifact(job, db)
    if not artifact:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="No approved artifact available"
        )
    
    # Check if renderer is configured (it's not in this implementation)
    # Return 503 for unconfigured renderer
    raise HTTPException(
        status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
        detail="Renderer or requested export capability is not configured"
    )
