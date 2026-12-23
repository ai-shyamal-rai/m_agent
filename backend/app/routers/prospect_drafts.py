import logging
from typing import Any

from fastapi import APIRouter, Depends, HTTPException, status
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

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import ProspectDraft, ActivityEvent
from app.schemas import (
    ProspectDraftCreate,
    ProspectDraftResponse,
    ProspectDraftListResponse,
    ActivityEventResponse,
)
from app.services.ai_service import generate_report_sections

logger = logging.getLogger(__name__)

router = APIRouter(tags=["prospect-drafts"])


@router.get("/prospect-drafts", response_model=ProspectDraftListResponse)
def list_prospect_drafts(
    status: str | None = None,
    db: Session = Depends(get_db),
):
    """List prospect drafts with optional status filter."""
    query = db.query(ProspectDraft)
    
    if status:
        query = query.filter(ProspectDraft.status == status)
    
    drafts = query.order_by(ProspectDraft.last_updated_at.desc()).all()
    total = query.count()
    
    return ProspectDraftListResponse(
        items=[ProspectDraftResponse.model_validate(d) for d in drafts],
        total=total,
    )


@router.post(
    "/prospect-drafts",
    response_model=ProspectDraftResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_prospect_draft(
    draft_data: ProspectDraftCreate,
    db: Session = Depends(get_db),
):
    """Create a new prospect draft."""
    # Validate that at least company_name or company_website is provided
    if not draft_data.company_name and not draft_data.company_website:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Either company_name or company_website must be provided",
        )
    
    # Detect conflicts
    conflicts = _detect_conflicts(draft_data.model_dump())
    
    # Create draft
    draft = ProspectDraft(
        company_name=draft_data.company_name,
        company_website=draft_data.company_website,
        industry_domain=draft_data.industry_domain,
        operating_regions=draft_data.operating_regions,
        contact_person=draft_data.contact_person,
        known_business_requirements=draft_data.known_business_requirements,
        research_instructions=draft_data.research_instructions,
        research_depth=draft_data.research_depth,
        status="draft",
        conflicts_detected=conflicts,
    )
    
    db.add(draft)
    db.flush()  # Get the ID
    
    # Log activity event
    event = ActivityEvent(
        draft_id=draft.id,
        title="Draft created",
        text=f"Prospect draft created for {draft.company_name or draft.company_website}",
    )
    db.add(event)
    
    db.commit()
    db.refresh(draft)
    
    return ProspectDraftResponse.model_validate(draft)


@router.get("/prospect-drafts/{draft_id}", response_model=ProspectDraftResponse)
def get_prospect_draft(
    draft_id: int,
    db: Session = Depends(get_db),
):
    """Get a specific prospect draft."""
    draft = db.get(ProspectDraft, draft_id)
    if not draft:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Prospect draft {draft_id} was not found",
        )
    
    return ProspectDraftResponse.model_validate(draft)


@router.put("/prospect-drafts/{draft_id}", response_model=ProspectDraftResponse)
def update_prospect_draft(
    draft_id: int,
    draft_data: ProspectDraftCreate,
    db: Session = Depends(get_db),
):
    """Update a prospect draft."""
    draft = db.get(ProspectDraft, draft_id)
    if not draft:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Prospect draft {draft_id} was not found",
        )
    
    # Validate that at least company_name or company_website is provided
    if not draft_data.company_name and not draft_data.company_website:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Either company_name or company_website must be provided",
        )
    
    # Detect conflicts
    conflicts = _detect_conflicts(draft_data.model_dump())
    
    # Update fields
    draft.company_name = draft_data.company_name
    draft.company_website = draft_data.company_website
    draft.industry_domain = draft_data.industry_domain
    draft.operating_regions = draft_data.operating_regions
    draft.contact_person = draft_data.contact_person
    draft.known_business_requirements = draft_data.known_business_requirements
    draft.research_instructions = draft_data.research_instructions
    draft.research_depth = draft_data.research_depth
    draft.conflicts_detected = conflicts
    
    # Log activity event
    event = ActivityEvent(
        draft_id=draft.id,
        title="Draft updated",
        text=f"Prospect draft updated for {draft.company_name or draft.company_website}",
    )
    db.add(event)
    
    db.commit()
    db.refresh(draft)
    
    return ProspectDraftResponse.model_validate(draft)


@router.delete("/prospect-drafts/{draft_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_prospect_draft(
    draft_id: int,
    db: Session = Depends(get_db),
):
    """Delete a prospect draft."""
    draft = db.get(ProspectDraft, draft_id)
    if not draft:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Prospect draft {draft_id} was not found",
        )
    
    # Log activity event before deletion
    event = ActivityEvent(
        draft_id=None,  # Will be null after deletion
        title="Draft deleted",
        text=f"Prospect draft deleted for {draft.company_name or draft.company_website}",
    )
    db.add(event)
    
    db.delete(draft)
    db.commit()
    
    return None


@router.get(
    "/prospect-drafts/{draft_id}/activity",
    response_model=list[ActivityEventResponse],
)
def get_draft_activity(
    draft_id: int,
    db: Session = Depends(get_db),
):
    """Get activity events for a prospect draft."""
    # Verify draft exists
    draft = db.get(ProspectDraft, draft_id)
    if not draft:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Prospect draft {draft_id} was not found",
        )
    
    events = (
        db.query(ActivityEvent)
        .filter(ActivityEvent.draft_id == draft_id)
        .order_by(ActivityEvent.created_at.desc())
        .all()
    )
    
    return [ActivityEventResponse.model_validate(e) for e in events]


@router.post(
    "/prospect-drafts/{draft_id}/generate",
    response_model=dict[str, Any],
    status_code=status.HTTP_201_CREATED,
)
def generate_report_from_draft(
    draft_id: int,
    db: Session = Depends(get_db),
):
    """Generate a research report from a prospect draft."""
    from app.models import ResearchReport
    from app.schemas.research_report import ResearchReportResponse
    
    draft = db.get(ProspectDraft, draft_id)
    if not draft:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Prospect draft {draft_id} was not found",
        )
    
    # Generate report sections using AI
    sections = generate_report_sections(
        company_name=draft.company_name,
        company_website=draft.company_website,
        industry_domain=draft.industry_domain,
        operating_regions=draft.operating_regions,
        contact_person=draft.contact_person,
        known_business_requirements=draft.known_business_requirements,
        research_instructions=draft.research_instructions,
        research_depth=draft.research_depth,
    )
    
    # Create research report
    report = ResearchReport(
        company_name=draft.company_name,
        company_website=draft.company_website,
        industry_domain=draft.industry_domain,
        operating_regions=draft.operating_regions,
        contact_person=draft.contact_person,
        known_business_requirements=draft.known_business_requirements,
        research_instructions=draft.research_instructions,
        research_depth=draft.research_depth,
        status="complete",
        review_status="none",
        source_status="No verified sources available",
        report_sections=sections,
        conflicts_detected=draft.conflicts_detected,
    )
    
    db.add(report)
    db.flush()
    
    # Log activity events
    event = ActivityEvent(
        draft_id=draft.id,
        report_id=report.id,
        title="Report generated",
        text=f"Research report generated from draft for {draft.company_name or draft.company_website}",
    )
    db.add(event)
    
    report_event = ActivityEvent(
        report_id=report.id,
        title="Report created",
        text=f"Research report created for {report.company_name or report.company_website}",
    )
    db.add(report_event)
    
    db.commit()
    db.refresh(report)
    
    return ResearchReportResponse.model_validate(report).model_dump()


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
