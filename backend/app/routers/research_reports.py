import logging
from typing import Any, Literal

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

from sqlalchemy import or_, func
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import ResearchReport, ActivityEvent, ProspectDraft
from app.schemas import (
    ReportCreate,
    ReportUpdate,
    ResearchReportResponse,
    ResearchReportListResponse,
    ReportStats,
    ActivityEventResponse,
)
from app.services.ai_service import generate_report_sections

logger = logging.getLogger(__name__)

router = APIRouter(tags=["research-reports"])


@router.get("/research-reports", response_model=ResearchReportListResponse)
def list_research_reports(
    status: str | None = Query(None, pattern="^(in_progress|complete|needs_attention)?$"),
    q: str | None = Query(None, max_length=200),
    db: Session = Depends(get_db),
):
    """List research reports with optional status filter and search."""
    query = db.query(ResearchReport)
    
    if status:
        query = query.filter(ResearchReport.status == status)
    
    if q:
        search_term = f"%{q}%"
        query = query.filter(
            or_(
                ResearchReport.company_name.ilike(search_term),
                ResearchReport.operating_regions.ilike(search_term),
            )
        )
    
    reports = query.order_by(ResearchReport.last_updated_at.desc()).all()
    total = query.count()
    
    return ResearchReportListResponse(
        items=[ResearchReportResponse.model_validate(r) for r in reports],
        total=total,
    )


@router.get("/research-reports/stats", response_model=ReportStats)
def get_report_stats(
    db: Session = Depends(get_db),
):
    """Get report counts by status."""
    # Count drafts
    drafts_count = db.query(ProspectDraft).filter(ProspectDraft.status == "draft").count()
    
    # Count reports by status
    in_progress_count = db.query(ResearchReport).filter(ResearchReport.status == "in_progress").count()
    complete_count = db.query(ResearchReport).filter(ResearchReport.status == "complete").count()
    needs_attention_count = db.query(ResearchReport).filter(ResearchReport.status == "needs_attention").count()
    
    return ReportStats(
        drafts=drafts_count,
        in_progress=in_progress_count,
        complete=complete_count,
        needs_attention=needs_attention_count,
    )


@router.post(
    "/research-reports",
    response_model=ResearchReportResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_research_report(
    report_data: ReportCreate,
    db: Session = Depends(get_db),
):
    """Create a research report directly."""
    # Detect conflicts
    conflicts = _detect_conflicts(report_data.model_dump())
    
    # Create report
    report = ResearchReport(
        company_name=report_data.company_name,
        company_website=report_data.company_website,
        industry_domain=report_data.industry_domain,
        operating_regions=report_data.operating_regions,
        contact_person=report_data.contact_person,
        known_business_requirements=report_data.known_business_requirements,
        research_instructions=report_data.research_instructions,
        research_depth=report_data.research_depth,
        status="in_progress",
        review_status="none",
        source_status="No verified sources available",
        report_sections={},
        conflicts_detected=conflicts,
    )
    
    db.add(report)
    db.flush()
    
    # Log activity event
    event = ActivityEvent(
        report_id=report.id,
        title="Report created",
        text=f"Research report created for {report.company_name}",
    )
    db.add(event)
    
    db.commit()
    db.refresh(report)
    
    return ResearchReportResponse.model_validate(report)


@router.get("/research-reports/{report_id}", response_model=ResearchReportResponse)
def get_research_report(
    report_id: int,
    db: Session = Depends(get_db),
):
    """Get a specific research report."""
    report = db.get(ResearchReport, report_id)
    if not report:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Research report {report_id} was not found",
        )
    
    return ResearchReportResponse.model_validate(report)


@router.put("/research-reports/{report_id}", response_model=ResearchReportResponse)
def update_research_report(
    report_id: int,
    report_data: ReportUpdate,
    db: Session = Depends(get_db),
):
    """Update prospect details on a research report."""
    report = db.get(ResearchReport, report_id)
    if not report:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Research report {report_id} was not found",
        )
    
    # Update only provided fields
    update_data = report_data.model_dump(exclude_unset=True)
    
    # Detect conflicts with updated data
    full_data = {
        "company_name": report.company_name,
        "company_website": report.company_website,
        "industry_domain": report.industry_domain,
        "operating_regions": report.operating_regions,
        "contact_person": report.contact_person,
        "known_business_requirements": report.known_business_requirements,
        "research_instructions": report.research_instructions,
    }
    full_data.update(update_data)
    conflicts = _detect_conflicts(full_data)
    
    for field, value in update_data.items():
        setattr(report, field, value)
    
    report.conflicts_detected = conflicts
    
    # Log activity event
    event = ActivityEvent(
        report_id=report.id,
        title="Report updated",
        text=f"Prospect details updated for {report.company_name}",
    )
    db.add(event)
    
    db.commit()
    db.refresh(report)
    
    return ResearchReportResponse.model_validate(report)


@router.delete("/research-reports/{report_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_research_report(
    report_id: int,
    db: Session = Depends(get_db),
):
    """Delete a research report."""
    report = db.get(ResearchReport, report_id)
    if not report:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Research report {report_id} was not found",
        )
    
    # Log activity event before deletion
    event = ActivityEvent(
        report_id=None,
        title="Report deleted",
        text=f"Research report deleted for {report.company_name}",
    )
    db.add(event)
    
    db.delete(report)
    db.commit()
    
    return None


@router.post("/research-reports/{report_id}/generate", response_model=ResearchReportResponse)
def regenerate_report(
    report_id: int,
    db: Session = Depends(get_db),
):
    """Generate or regenerate report sections."""
    report = db.get(ResearchReport, report_id)
    if not report:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Research report {report_id} was not found",
        )
    
    # Generate report sections using AI
    sections = generate_report_sections(
        company_name=report.company_name,
        company_website=report.company_website,
        industry_domain=report.industry_domain,
        operating_regions=report.operating_regions,
        contact_person=report.contact_person,
        known_business_requirements=report.known_business_requirements,
        research_instructions=report.research_instructions,
        research_depth=report.research_depth,
    )
    
    # Update report
    report.report_sections = sections
    report.status = "complete"
    
    # Log activity event
    event = ActivityEvent(
        report_id=report.id,
        title="Report regenerated",
        text=f"Research report regenerated for {report.company_name}",
    )
    db.add(event)
    
    db.commit()
    db.refresh(report)
    
    return ResearchReportResponse.model_validate(report)


@router.patch("/research-reports/{report_id}/review-status", response_model=ResearchReportResponse)
def update_review_status(
    report_id: int,
    review_status_data: dict[str, str],
    db: Session = Depends(get_db),
):
    """Update review status of a research report."""
    valid_review_statuses = [
        "none",
        "company profile needs confirmation",
        "industry analysis needs confirmation",
        "market trends need external verification",
        "requirements need confirmation",
        "business challenges need confirmation",
        "solution suitability and assumptions need review",
    ]
    
    review_status = review_status_data.get("review_status")
    if not review_status:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="review_status is required",
        )
    
    if review_status not in valid_review_statuses:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=f"Invalid review_status value. Must be one of: {', '.join(valid_review_statuses)}",
        )
    
    report = db.get(ResearchReport, report_id)
    if not report:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Research report {report_id} was not found",
        )
    
    report.review_status = review_status
    
    # Log activity event
    event = ActivityEvent(
        report_id=report.id,
        title="Review status updated",
        text=f"Review status changed to '{review_status}' for {report.company_name}",
    )
    db.add(event)
    
    db.commit()
    db.refresh(report)
    
    return ResearchReportResponse.model_validate(report)


@router.get(
    "/research-reports/{report_id}/activity",
    response_model=list[ActivityEventResponse],
)
def get_report_activity(
    report_id: int,
    db: Session = Depends(get_db),
):
    """Get activity events for a research report."""
    # Verify report exists
    report = db.get(ResearchReport, report_id)
    if not report:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Research report {report_id} was not found",
        )
    
    events = (
        db.query(ActivityEvent)
        .filter(ActivityEvent.report_id == report_id)
        .order_by(ActivityEvent.created_at.desc())
        .all()
    )
    
    return [ActivityEventResponse.model_validate(e) for e in events]


def _detect_conflicts(data: dict[str, Any]) -> list[dict[str, str]]:
    """Detect conflicts in prospect data.
    
    Args:
        data: Prospect data dictionary
        
    Returns:
        List of conflict objects with field and message
    """
    conflicts = []
    
    # Check for potential conflicts between company name and website
    if data.get("company_name") and data.get("company_website"):
        company_name = data["company_name"].lower().replace(" ", "")
        website = data["company_website"].lower()
        # Simple check if company name appears in website
        if company_name[:4] not in website and website not in company_name:
            conflicts.append({
                "field": "company_website",
                "message": "Company website may not match the company name provided",
            })
    
    # Check for conflicting operating regions
    if data.get("operating_regions") and data.get("industry_domain"):
        # Example: if industry is highly regulated but regions include multiple jurisdictions
        regulated_industries = ["finance", "banking", "healthcare", "pharmaceutical", "insurance"]
        industry = (data.get("industry_domain") or "").lower()
        regions = (data.get("operating_regions") or "").lower()
        
        is_regulated = any(r in industry for r in regulated_industries)
        has_multiple_regions = len([r for r in regions.split(",") if r.strip()]) > 2
        
        if is_regulated and has_multiple_regions:
            conflicts.append({
                "field": "operating_regions",
                "message": "Multiple operating regions in a regulated industry may require additional compliance verification",
            })
    
    return conflicts
