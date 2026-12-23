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

from sqlalchemy import Column, Integer, String, Text, DateTime, JSON
from sqlalchemy.sql import func

from app.database import Base


class ResearchReport(Base):
    """Stores research reports with AI-generated analysis sections and review status."""
    __tablename__ = "researchai_research_reports"

    id = Column(Integer, primary_key=True, index=True)
    company_name = Column(String(255), nullable=True)
    company_website = Column(String(500), nullable=True)
    industry_domain = Column(String(255), nullable=True)
    operating_regions = Column(Text, nullable=True)
    contact_person = Column(String(255), nullable=True)
    known_business_requirements = Column(Text, nullable=True)
    research_instructions = Column(Text, nullable=True)
    research_depth = Column(String(50), default="standard")
    status = Column(String(50), default="in_progress")
    review_status = Column(String(100), default="none")
    source_status = Column(String(100), default="No verified sources available")
    report_sections = Column(JSON, default=dict)
    conflicts_detected = Column(JSON, default=list)
    created_by_email = Column(String(255), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    last_updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
