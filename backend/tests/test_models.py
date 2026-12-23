import pytest
from datetime import datetime

from app.models import ProspectDraft, ResearchReport, ActivityEvent


class TestProspectDraft:
    """Tests for ProspectDraft model."""
    
    def test_creates_draft_with_required_fields(self, db_session):
        """Test that a draft can be created with minimal required fields."""
        draft = ProspectDraft(
            company_name="Test Company",
        )
        db_session.add(draft)
        db_session.flush()
        
        assert draft.id is not None
        assert draft.company_name == "Test Company"
        assert draft.status == "draft"
        assert draft.research_depth == "standard"
        assert draft.conflicts_detected == []
    
    def test_creates_draft_with_all_fields(self, db_session):
        """Test that a draft can be created with all fields."""
        draft = ProspectDraft(
            company_name="Full Company",
            company_website="https://full.example.com",
            industry_domain="Technology",
            operating_regions="UAE, Saudi Arabia",
            contact_person="John Doe",
            known_business_requirements="Custom ERP system",
            research_instructions="Focus on scalability",
            research_depth="detailed",
        )
        db_session.add(draft)
        db_session.flush()
        
        assert draft.company_name == "Full Company"
        assert draft.company_website == "https://full.example.com"
        assert draft.industry_domain == "Technology"
        assert draft.operating_regions == "UAE, Saudi Arabia"
        assert draft.contact_person == "John Doe"
        assert draft.known_business_requirements == "Custom ERP system"
        assert draft.research_instructions == "Focus on scalability"
        assert draft.research_depth == "detailed"
    
    def test_conflicts_detected_defaults_to_empty_list(self, db_session):
        """Test that conflicts_detected defaults to an empty list."""
        draft = ProspectDraft(company_name="Test")
        db_session.add(draft)
        db_session.flush()
        
        assert draft.conflicts_detected == []
    
    def test_conflicts_detected_can_store_objects(self, db_session):
        """Test that conflicts_detected can store conflict objects."""
        conflicts = [
            {"field": "company_website", "message": "Website may not match company name"}
        ]
        draft = ProspectDraft(
            company_name="Test",
            conflicts_detected=conflicts,
        )
        db_session.add(draft)
        db_session.flush()
        
        assert draft.conflicts_detected == conflicts


class TestResearchReport:
    """Tests for ResearchReport model."""
    
    def test_creates_report_with_required_fields(self, db_session):
        """Test that a report can be created with required fields."""
        report = ResearchReport(
            company_name="Test Report Company",
        )
        db_session.add(report)
        db_session.flush()
        
        assert report.id is not None
        assert report.company_name == "Test Report Company"
        assert report.status == "in_progress"
        assert report.review_status == "none"
        assert report.source_status == "No verified sources available"
    
    def test_creates_report_with_all_fields(self, db_session):
        """Test that a report can be created with all fields."""
        sections = {
            "company_profile_topics": [
                {"id": "cp-1", "topic": "Background", "finding": "Test", "evidence": "Not verified", "next_step": "Verify"}
            ]
        }
        
        report = ResearchReport(
            company_name="Full Report Company",
            company_website="https://report.example.com",
            industry_domain="Finance",
            operating_regions="UAE",
            contact_person="Jane Smith",
            known_business_requirements="Risk assessment system",
            research_instructions="Focus on compliance",
            research_depth="detailed",
            status="complete",
            review_status="company profile needs confirmation",
            source_status="Some sources verified",
            report_sections=sections,
        )
        db_session.add(report)
        db_session.flush()
        
        assert report.company_name == "Full Report Company"
        assert report.status == "complete"
        assert report.review_status == "company profile needs confirmation"
        assert report.report_sections == sections
    
    def test_report_sections_defaults_to_empty_dict(self, db_session):
        """Test that report_sections defaults to an empty dict."""
        report = ResearchReport(company_name="Test")
        db_session.add(report)
        db_session.flush()
        
        assert report.report_sections == {}
    
    def test_status_can_be_updated(self, db_session):
        """Test that status can be updated to valid values."""
        report = ResearchReport(company_name="Test")
        db_session.add(report)
        db_session.flush()
        
        report.status = "complete"
        db_session.flush()
        
        assert report.status == "complete"


class TestActivityEvent:
    """Tests for ActivityEvent model."""
    
    def test_creates_event_for_draft(self, db_session):
        """Test that an activity event can be created for a draft."""
        draft = ProspectDraft(company_name="Test Company")
        db_session.add(draft)
        db_session.flush()
        
        event = ActivityEvent(
            draft_id=draft.id,
            title="Draft created",
            text="Prospect draft created for Test Company",
        )
        db_session.add(event)
        db_session.flush()
        
        assert event.id is not None
        assert event.draft_id == draft.id
        assert event.report_id is None
        assert event.title == "Draft created"
    
    def test_creates_event_for_report(self, db_session):
        """Test that an activity event can be created for a report."""
        report = ResearchReport(company_name="Test Report")
        db_session.add(report)
        db_session.flush()
        
        event = ActivityEvent(
            report_id=report.id,
            title="Report generated",
            text="AI analysis completed for Test Report",
        )
        db_session.add(event)
        db_session.flush()
        
        assert event.id is not None
        assert event.report_id == report.id
        assert event.draft_id is None
        assert event.title == "Report generated"
    
    def test_event_can_link_both_draft_and_report(self, db_session):
        """Test that an event can link to both draft and report."""
        draft = ProspectDraft(company_name="Test")
        report = ResearchReport(company_name="Test")
        db_session.add_all([draft, report])
        db_session.flush()
        
        event = ActivityEvent(
            draft_id=draft.id,
            report_id=report.id,
            title="Report generated from draft",
            text="Report created from draft",
        )
        db_session.add(event)
        db_session.flush()
        
        assert event.draft_id == draft.id
        assert event.report_id == report.id
    
    def test_title_is_required(self, db_session):
        """Test that title is required (not nullable)."""
        event = ActivityEvent(
            title="Test Event",
        )
        db_session.add(event)
        db_session.flush()
        
        assert event.title == "Test Event"
    
    def test_text_is_optional(self, db_session):
        """Test that text is optional (nullable)."""
        event = ActivityEvent(
            title="Event without text",
            text=None,
        )
        db_session.add(event)
        db_session.flush()
        
        assert event.text is None
