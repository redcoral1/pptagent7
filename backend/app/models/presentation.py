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

from sqlalchemy import JSON
import uuid
from datetime import datetime

from sqlalchemy import Boolean, DateTime, ForeignKey, Integer, Numeric, SmallInteger, String, Text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import relationship

from app.database import Base
from sqlalchemy import Column


class PresentationJob(Base):
    """Presentation job model."""
    __tablename__ = "deckforge_presentation_jobs"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    owner_id = Column(UUID(as_uuid=True), ForeignKey("deckforge_users.id", ondelete="CASCADE"), nullable=False, index=True)
    topic = Column(String(500), nullable=False)
    objective = Column(Text, nullable=False)
    audience = Column(Text, nullable=False)
    intended_use = Column(Text, nullable=False)
    slide_count = Column(Integer, nullable=True)
    duration_minutes = Column(Integer, nullable=True)
    tone = Column(String(100), nullable=True)
    language = Column(String(35), nullable=False, default="en")
    aspect_ratio = Column(String(20), nullable=False, default="16:9")
    output_format = Column(String(20), nullable=False, default="pptx")
    constraints = Column(JSONB().with_variant(JSON(), "sqlite"), nullable=False, default=dict)
    status = Column(String(40), nullable=False, default="brief_submitted", index=True)
    progress_percent = Column(SmallInteger, nullable=False, default=0)
    checkpoint = Column(String(80), nullable=True)
    clarification_items = Column(JSONB().with_variant(JSON(), "sqlite"), nullable=False, default=list)
    execution_metadata = Column(JSONB().with_variant(JSON(), "sqlite"), nullable=False, default=dict)
    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    owner = relationship("User", back_populates="presentation_jobs")
    source_assets = relationship("SourceAsset", back_populates="presentation_job", cascade="all, delete-orphan")
    theme_profiles = relationship("ThemeProfile", back_populates="presentation_job", cascade="all, delete-orphan")
    storylines = relationship("Storyline", back_populates="presentation_job", cascade="all, delete-orphan")
    artifacts = relationship("PresentationArtifact", back_populates="presentation_job", cascade="all, delete-orphan")
    facts = relationship("Fact", back_populates="presentation_job", cascade="all, delete-orphan")


class SourceAsset(Base):
    """Uploaded source file metadata model."""
    __tablename__ = "deckforge_source_assets"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    presentation_job_id = Column(UUID(as_uuid=True), ForeignKey("deckforge_presentation_jobs.id", ondelete="CASCADE"), nullable=False, index=True)
    uploaded_by = Column(UUID(as_uuid=True), ForeignKey("deckforge_users.id"), nullable=False)
    original_filename = Column(String(255), nullable=False)
    media_type = Column(String(150), nullable=False)
    file_type = Column(String(20), nullable=False)
    size_bytes = Column(Integer, nullable=False)
    storage_key = Column(Text, nullable=False)
    validation_status = Column(String(30), nullable=False)
    malware_scan_status = Column(String(30), nullable=False, default="pending")
    extraction_status = Column(String(30), nullable=False, default="pending")
    extraction_metadata = Column(JSONB().with_variant(JSON(), "sqlite"), nullable=False, default=dict)
    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)

    # Relationships
    presentation_job = relationship("PresentationJob", back_populates="source_assets")
    source_references = relationship("SourceReference", back_populates="source_asset", cascade="all, delete-orphan")


class SourceReference(Base):
    """Source provenance reference model."""
    __tablename__ = "deckforge_source_references"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    source_asset_id = Column(UUID(as_uuid=True), ForeignKey("deckforge_source_assets.id", ondelete="CASCADE"), nullable=False, index=True)
    fact_id = Column(UUID(as_uuid=True), ForeignKey("deckforge_facts.id", ondelete="CASCADE"), nullable=True, index=True)
    location_type = Column(String(20), nullable=False)
    location_value = Column(String(255), nullable=True)
    excerpt = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)

    # Relationships
    source_asset = relationship("SourceAsset", back_populates="source_references")
    fact = relationship("Fact", back_populates="source_references")


class Fact(Base):
    """Extracted fact model."""
    __tablename__ = "deckforge_facts"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    presentation_job_id = Column(UUID(as_uuid=True), ForeignKey("deckforge_presentation_jobs.id", ondelete="CASCADE"), nullable=False, index=True)
    label = Column(String(500), nullable=False)
    value = Column(JSONB().with_variant(JSON(), "sqlite"), nullable=False)
    unit = Column(String(100), nullable=True)
    classification = Column(String(30), nullable=False)
    confidence = Column(Numeric(5, 4), nullable=True)
    review_status = Column(String(30), nullable=False, default="unreviewed")
    conflict_group = Column(UUID(as_uuid=True), nullable=True, index=True)
    warning = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)

    # Relationships
    presentation_job = relationship("PresentationJob", back_populates="facts")
    source_references = relationship("SourceReference", back_populates="fact")


class ThemeProfile(Base):
    """Template theme profile model."""
    __tablename__ = "deckforge_theme_profiles"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    presentation_job_id = Column(UUID(as_uuid=True), ForeignKey("deckforge_presentation_jobs.id", ondelete="CASCADE"), nullable=False, index=True)
    source_asset_id = Column(UUID(as_uuid=True), ForeignKey("deckforge_source_assets.id"), nullable=False)
    profile_data = Column(JSONB().with_variant(JSON(), "sqlite"), nullable=False, default=dict)
    preview_data = Column(JSONB().with_variant(JSON(), "sqlite"), nullable=False, default=dict)
    analysis_status = Column(String(30), nullable=False)
    warnings = Column(JSONB().with_variant(JSON(), "sqlite"), nullable=False, default=list)
    confirmed_at = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)

    # Relationships
    presentation_job = relationship("PresentationJob", back_populates="theme_profiles")


class Storyline(Base):
    """Presentation storyline model."""
    __tablename__ = "deckforge_storylines"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    presentation_job_id = Column(UUID(as_uuid=True), ForeignKey("deckforge_presentation_jobs.id", ondelete="CASCADE"), nullable=False, index=True)
    version_number = Column(Integer, nullable=False)
    thesis = Column(Text, nullable=False)
    sections = Column(JSONB().with_variant(JSON(), "sqlite"), nullable=False, default=list)
    evidence_gaps = Column(JSONB().with_variant(JSON(), "sqlite"), nullable=False, default=list)
    status = Column(String(30), nullable=False, default="draft")
    approved_at = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)

    # Relationships
    presentation_job = relationship("PresentationJob", back_populates="storylines")
    slide_specs = relationship("SlideSpec", back_populates="storyline", cascade="all, delete-orphan")


class SlideSpec(Base):
    """Slide specification model."""
    __tablename__ = "deckforge_slide_specs"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    storyline_id = Column(UUID(as_uuid=True), ForeignKey("deckforge_storylines.id", ondelete="CASCADE"), nullable=False, index=True)
    position = Column(Integer, nullable=False)
    purpose = Column(Text, nullable=False)
    headline = Column(String(500), nullable=False)
    key_takeaway = Column(Text, nullable=False)
    slide_content = Column(JSONB().with_variant(JSON(), "sqlite"), nullable=False, default=dict)
    locked = Column(Boolean, nullable=False, default=False)
    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    storyline = relationship("Storyline", back_populates="slide_specs")
    element_specs = relationship("ElementSpec", back_populates="slide_spec", cascade="all, delete-orphan")


class ElementSpec(Base):
    """Visual element specification model."""
    __tablename__ = "deckforge_element_specs"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    slide_spec_id = Column(UUID(as_uuid=True), ForeignKey("deckforge_slide_specs.id", ondelete="CASCADE"), nullable=False, index=True)
    component_id = Column(String(150), nullable=False)
    element_type = Column(String(50), nullable=False)
    specification = Column(JSONB().with_variant(JSON(), "sqlite"), nullable=False, default=dict)
    locked = Column(Boolean, nullable=False, default=False)
    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    slide_spec = relationship("SlideSpec", back_populates="element_specs")


class PresentationArtifact(Base):
    """Generated presentation artifact model."""
    __tablename__ = "deckforge_presentation_artifacts"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    presentation_job_id = Column(UUID(as_uuid=True), ForeignKey("deckforge_presentation_jobs.id", ondelete="CASCADE"), nullable=False, index=True)
    version_number = Column(Integer, nullable=False)
    pptx_storage_key = Column(Text, nullable=True)
    pdf_storage_key = Column(Text, nullable=True)
    manifest = Column(JSONB().with_variant(JSON(), "sqlite"), nullable=False, default=dict)
    change_summary = Column(Text, nullable=True)
    approval_status = Column(String(30), nullable=False, default="pending")
    approved_by = Column(UUID(as_uuid=True), ForeignKey("deckforge_users.id"), nullable=True)
    approved_at = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)

    # Relationships
    presentation_job = relationship("PresentationJob", back_populates="artifacts")
    qa_results = relationship("QAResult", back_populates="artifact", cascade="all, delete-orphan")


class QAResult(Base):
    """Quality assurance result model."""
    __tablename__ = "deckforge_qa_results"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    presentation_artifact_id = Column(UUID(as_uuid=True), ForeignKey("deckforge_presentation_artifacts.id", ondelete="CASCADE"), nullable=False, index=True)
    status = Column(String(30), nullable=False)
    findings = Column(JSONB().with_variant(JSON(), "sqlite"), nullable=False, default=list)
    summary = Column(JSONB().with_variant(JSON(), "sqlite"), nullable=False, default=dict)
    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)

    # Relationships
    artifact = relationship("PresentationArtifact", back_populates="qa_results")
