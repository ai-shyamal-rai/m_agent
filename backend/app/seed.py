import logging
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

from app.models import ProspectDraft, ResearchReport, ActivityEvent

logger = logging.getLogger(__name__)


def seed_data(db: Session) -> None:
    """Seed demo data for the application.
    
    Inserts sample drafts, reports, and activity events when tables are empty.
    Runs synchronously at startup, every time.
    """
    try:
        _seed_drafts(db)
        _seed_reports(db)
        _seed_activity_events(db)
    except Exception as e:
        logger.exception("Seed data failed: %s", e)
        db.rollback()


def _seed_drafts(db: Session) -> None:
    """Seed prospect drafts."""
    if db.query(ProspectDraft.id).first() is not None:
        return
    
    drafts = [
        ProspectDraft(
            company_name="TechCorp Solutions",
            company_website="https://techcorp.example.com",
            industry_domain="Technology Services",
            operating_regions="UAE, Saudi Arabia, Qatar",
            contact_person="Ahmed Hassan",
            known_business_requirements="Digital transformation of legacy systems, cloud migration",
            research_instructions="Focus on enterprise software solutions",
            research_depth="standard",
            status="draft",
            conflicts_detected=[],
        ),
        ProspectDraft(
            company_name="Global Finance Partners",
            company_website="https://globalfinance.example.org",
            industry_domain="Financial Services",
            operating_regions="UAE, Bahrain, Kuwait",
            contact_person="Fatima Al-Rashid",
            known_business_requirements="AI-powered analytics for risk assessment",
            research_instructions="Prioritize regulatory compliance considerations",
            research_depth="detailed",
            status="draft",
            conflicts_detected=[],
        ),
        ProspectDraft(
            company_name="HealthFirst Medical",
            company_website="https://healthfirst.example.net",
            industry_domain="Healthcare",
            operating_regions="UAE, Oman",
            contact_person="Dr. Sarah Chen",
            known_business_requirements="Patient management system, telemedicine platform",
            research_instructions="",
            research_depth="standard",
            status="draft",
            conflicts_detected=[],
        ),
    ]
    
    db.add_all(drafts)
    db.commit()
    logger.info("Seeded %d prospect drafts", len(drafts))


def _seed_reports(db: Session) -> None:
    """Seed research reports."""
    if db.query(ResearchReport.id).first() is not None:
        return
    
    reports = [
        ResearchReport(
            company_name="InnovateTech LLC",
            company_website="https://innovatetech.example.com",
            industry_domain="Software Development",
            operating_regions="UAE, Global",
            contact_person="Mohammed Al-Mansouri",
            known_business_requirements="Custom ERP system, mobile app development",
            research_instructions="Focus on scalability and integration capabilities",
            research_depth="standard",
            status="complete",
            review_status="none",
            source_status="No verified sources available",
            report_sections=_get_complete_report_sections(),
            conflicts_detected=[],
        ),
        ResearchReport(
            company_name="RetailMax Group",
            company_website="https://retailmax.example.org",
            industry_domain="Retail",
            operating_regions="Saudi Arabia, UAE",
            contact_person="Layla Ibrahim",
            known_business_requirements="E-commerce platform, inventory management",
            research_instructions="",
            research_depth="standard",
            status="needs_attention",
            review_status="company profile needs confirmation",
            source_status="No verified sources available",
            report_sections=_get_needs_attention_sections(),
            conflicts_detected=[
                {
                    "field": "operating_regions",
                    "message": "Multiple operating regions in a regulated industry may require additional compliance verification",
                }
            ],
        ),
        ResearchReport(
            company_name="EnergyPlus Solutions",
            company_website="https://energyplus.example.net",
            industry_domain="Energy",
            operating_regions="UAE",
            contact_person="Khalid Omar",
            known_business_requirements="IoT monitoring system, predictive maintenance",
            research_instructions="Focus on industrial IoT solutions",
            research_depth="detailed",
            status="in_progress",
            review_status="none",
            source_status="No verified sources available",
            report_sections={},
            conflicts_detected=[],
        ),
    ]
    
    db.add_all(reports)
    db.commit()
    logger.info("Seeded %d research reports", len(reports))


def _seed_activity_events(db: Session) -> None:
    """Seed activity events for existing drafts and reports."""
    if db.query(ActivityEvent.id).first() is not None:
        return
    
    events = []
    
    # Events for drafts
    drafts = db.query(ProspectDraft).all()
    for draft in drafts:
        events.append(ActivityEvent(
            draft_id=draft.id,
            title="Draft created",
            text=f"Prospect draft created for {draft.company_name}",
        ))
    
    # Events for reports
    reports = db.query(ResearchReport).all()
    for report in reports:
        events.append(ActivityEvent(
            report_id=report.id,
            title="Report created",
            text=f"Research report created for {report.company_name}",
        ))
        if report.status == "complete":
            events.append(ActivityEvent(
                report_id=report.id,
                title="Report generated",
                text=f"AI analysis completed for {report.company_name}",
            ))
        elif report.status == "needs_attention":
            events.append(ActivityEvent(
                report_id=report.id,
                title="Review required",
                text=f"Report requires review for {report.company_name}",
            ))
    
    db.add_all(events)
    db.commit()
    logger.info("Seeded %d activity events", len(events))


def _get_complete_report_sections() -> dict:
    """Return sample report sections for a complete report."""
    return {
        "company_profile_topics": [
            {
                "id": "cp-1",
                "topic": "Company Background",
                "finding": "InnovateTech LLC appears to be a software development company based on the provided information.",
                "evidence": "Not verified",
                "next_step": "Verify company history and background through official sources"
            },
            {
                "id": "cp-2",
                "topic": "Products and Services",
                "finding": "Company likely offers custom software development and ERP solutions.",
                "evidence": "Not verified",
                "next_step": "Verify product/service offerings through company website"
            },
            {
                "id": "cp-3",
                "topic": "Digital Presence",
                "finding": "Company has a web presence at the provided website URL.",
                "evidence": "Not verified",
                "next_step": "Analyze website content and digital footprint"
            }
        ],
        "industry_review_dimensions": [
            {
                "id": "ir-1",
                "topic": "Industry Context",
                "finding": "Software development industry in UAE is experiencing growth driven by digital transformation initiatives.",
                "evidence": "Unverified",
                "next_step": "Verify industry trends through market research reports"
            },
            {
                "id": "ir-2",
                "topic": "Emerging Technologies",
                "finding": "Cloud computing, AI, and low-code platforms are transforming the software development landscape.",
                "evidence": "Unverified",
                "next_step": "Verify technology trends in the region"
            }
        ],
        "global_market_trends": [
            {
                "id": "gmt-1",
                "scope": "Global",
                "topic": "Market Overview",
                "finding": "Global software development market continues to expand with increasing demand for digital solutions.",
                "evidence": "Unverified",
                "next_step": "Verify global market data from industry reports"
            },
            {
                "id": "gmt-2",
                "scope": "Operating regions",
                "topic": "Regional Considerations",
                "finding": "UAE technology sector is a regional hub with strong government support for digital initiatives.",
                "evidence": "Unverified",
                "next_step": "Verify regional market conditions"
            }
        ],
        "inferred_requirements": [
            {
                "id": "req-1",
                "topic": "Scalable Architecture",
                "basis": "Based on custom ERP and mobile app requirements",
                "status": "Unverified",
                "next_step": "Confirm scalability requirements with prospect"
            },
            {
                "id": "req-2",
                "topic": "Integration Capabilities",
                "basis": "Based on focus on integration capabilities in research instructions",
                "status": "Unverified",
                "next_step": "Confirm integration needs with existing systems"
            }
        ],
        "business_challenges": [
            {
                "id": "bc-1",
                "topic": "Legacy System Modernization",
                "basis": "Inferred from digital transformation context",
                "status": "Unverified",
                "next_step": "Verify current technology stack and modernization needs"
            },
            {
                "id": "bc-2",
                "topic": "Mobile-First Strategy",
                "basis": "Based on mobile app development requirement",
                "status": "Unverified",
                "next_step": "Confirm mobile platform priorities"
            }
        ],
        "solution_assessments": [
            {
                "id": "sa-1",
                "option_type": "Commercial",
                "recommendation": "Enterprise ERP platforms like SAP or Oracle could provide comprehensive solutions.",
                "suitability": "May be suitable for large-scale operations but requires assessment of customization needs.",
                "limitations": "High licensing costs and implementation complexity.",
                "assumptions": "Assumes budget for enterprise software licensing.",
                "advantages": "Needs review",
                "evidence": "Not verified"
            },
            {
                "id": "sa-2",
                "option_type": "Open-source",
                "recommendation": "Odoo or ERPNext could provide flexible, cost-effective alternatives.",
                "suitability": "May be suitable for organizations seeking customization flexibility.",
                "limitations": "Requires technical expertise for implementation and maintenance.",
                "assumptions": "Assumes in-house or contracted technical capability.",
                "advantages": "Needs review",
                "evidence": "Not verified"
            }
        ],
        "competitor_review_dimensions": [
            {
                "id": "crd-1",
                "comparison_area": "Direct Competitors",
                "finding": "Regional software development companies may offer similar custom solutions.",
                "status": "Unverified",
                "next_step": "Research direct competitors in UAE software development market"
            },
            {
                "id": "crd-2",
                "comparison_area": "Indirect Competitors",
                "finding": "Global software vendors and SaaS providers may compete for enterprise clients.",
                "status": "Unverified",
                "next_step": "Research global competitors entering regional market"
            }
        ],
        "feasibility_dimensions": [
            {
                "id": "fd-1",
                "dimension": "Technical",
                "assessment": "Unknown",
                "assumptions": "Not assessed",
                "information_gap": "Needs input"
            },
            {
                "id": "fd-2",
                "dimension": "Financial",
                "assessment": "Unknown",
                "assumptions": "No budget estimate",
                "information_gap": "Needs known constraints"
            },
            {
                "id": "fd-3",
                "dimension": "Operational",
                "assessment": "Unknown",
                "assumptions": "Not assessed",
                "information_gap": "Needs input"
            }
        ],
        "feasibility_dependencies": [
            {
                "id": "fdep-1",
                "dependency": "Technical Infrastructure",
                "finding": "Current infrastructure needs assessment for ERP deployment.",
                "status": "Needs confirmation",
                "next_step": "Assess existing IT infrastructure"
            }
        ],
        "risk_review_items": [
            {
                "id": "rr-1",
                "risk_area": "Implementation Risk",
                "finding": "Custom ERP implementations carry inherent delivery and integration risks.",
                "status": "Unverified",
                "next_step": "Assess implementation timeline and resource requirements"
            },
            {
                "id": "rr-2",
                "risk_area": "Technology Risk",
                "finding": "Technology choices need validation against long-term business needs.",
                "status": "Needs review",
                "next_step": "Review technology stack options"
            }
        ],
        "opportunity_areas": [
            {
                "id": "oa-1",
                "name": "Digital Transformation",
                "status": "Needs confirmation",
                "priority": "Unranked",
                "note": "Custom ERP and mobile app development align with digital transformation services."
            },
            {
                "id": "oa-2",
                "name": "AI and Automation",
                "status": "Needs confirmation",
                "priority": "Unranked",
                "note": "Potential for AI-powered features in ERP and mobile solutions."
            },
            {
                "id": "oa-3",
                "name": "System Integration",
                "status": "Needs confirmation",
                "priority": "Unranked",
                "note": "Integration capabilities are a stated priority in research instructions."
            }
        ],
        "final_assessment": {
            "summary": "InnovateTech LLC presents opportunities for custom software development engagement based on stated requirements for ERP and mobile app solutions.",
            "limitations": "All findings are unverified and require external research. No live research was performed.",
            "assumptions": "Analysis based on provided prospect details only.",
            "unknowns": "Market figures, financial data, and competitor details require verification."
        },
        "recommendations": [
            {
                "id": "rec-1",
                "recommendation": "Conduct detailed technical assessment of current systems and integration requirements.",
                "basis": "Based on custom ERP and integration focus requirements.",
                "status": "Unverified"
            },
            {
                "id": "rec-2",
                "recommendation": "Explore mobile-first development approach given mobile app requirement.",
                "basis": "Based on mobile app development requirement.",
                "status": "Unverified"
            }
        ]
    }


def _get_needs_attention_sections() -> dict:
    """Return sample report sections for a needs_attention report."""
    return {
        "company_profile_topics": [
            {
                "id": "cp-1",
                "topic": "Company Background",
                "finding": "RetailMax Group appears to be a retail company operating in Saudi Arabia and UAE.",
                "evidence": "Not verified",
                "next_step": "Verify company registration and business activities"
            }
        ],
        "industry_review_dimensions": [],
        "global_market_trends": [],
        "inferred_requirements": [],
        "business_challenges": [],
        "solution_assessments": [],
        "competitor_review_dimensions": [],
        "feasibility_dimensions": [
            {
                "id": "fd-1",
                "dimension": "Technical",
                "assessment": "Unknown",
                "assumptions": "Not assessed",
                "information_gap": "Needs input"
            }
        ],
        "feasibility_dependencies": [],
        "risk_review_items": [],
        "opportunity_areas": [],
        "final_assessment": None,
        "recommendations": []
    }
