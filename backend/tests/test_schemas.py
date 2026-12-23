import pytest
from pydantic import ValidationError

from app.schemas.prospect_draft import (
    ProspectDraftCreate,
    ProspectDraftResponse,
    ProspectDraftListResponse,
    ConflictItem,
)
from app.schemas.research_report import (
    ReportCreate,
    ReportUpdate,
    ResearchReportResponse,
    ResearchReportSummary,
    ResearchReportListResponse,
    ReportStats,
    ReportSections,
    CompanyProfileTopic,
    IndustryReviewDimension,
    GlobalMarketTrend,
    InferredRequirement,
    BusinessChallenge,
    SolutionAssessment,
    CompetitorReviewDimension,
    FeasibilityDimension,
    FeasibilityDependency,
    RiskReviewItem,
    OpportunityArea,
    FinalAssessment,
    Recommendation,
)
from app.schemas.activity_event import ActivityEventResponse


class TestConflictItem:
    """Tests for ConflictItem schema."""
    
    def test_creates_conflict_item(self):
        """Test that ConflictItem can be created."""
        item = ConflictItem(field="company_website", message="Website mismatch")
        assert item.field == "company_website"
        assert item.message == "Website mismatch"


class TestProspectDraftCreate:
    """Tests for ProspectDraftCreate schema."""
    
    def test_creates_with_company_name(self):
        """Test that draft can be created with company_name only."""
        draft = ProspectDraftCreate(company_name="Test Company")
        assert draft.company_name == "Test Company"
        assert draft.research_depth == "standard"
    
    def test_creates_with_company_website(self):
        """Test that draft can be created with company_website only."""
        draft = ProspectDraftCreate(company_website="https://test.example.com")
        assert draft.company_website == "https://test.example.com"
    
    def test_rejects_without_company_identifier(self):
        """Test that validation fails without company_name or company_website."""
        with pytest.raises(ValidationError) as exc_info:
            ProspectDraftCreate(industry_domain="Technology")
        
        assert "company_name or company_website" in str(exc_info.value).lower()
    
    def test_accepts_all_fields(self):
        """Test that all fields are accepted."""
        draft = ProspectDraftCreate(
            company_name="Full Company",
            company_website="https://full.example.com",
            industry_domain="Finance",
            operating_regions="UAE",
            contact_person="John Doe",
            known_business_requirements="Custom ERP",
            research_instructions="Focus on scalability",
            research_depth="detailed",
        )
        assert draft.company_name == "Full Company"
        assert draft.research_depth == "detailed"
    
    def test_rejects_invalid_research_depth(self):
        """Test that invalid research_depth is rejected."""
        with pytest.raises(ValidationError):
            ProspectDraftCreate(
                company_name="Test",
                research_depth="invalid",
            )


class TestProspectDraftResponse:
    """Tests for ProspectDraftResponse schema."""
    
    def test_validates_from_attributes(self):
        """Test that response can be created from ORM model."""
        from datetime import datetime
        from app.models import ProspectDraft
        
        draft = ProspectDraft(
            id=1,
            company_name="Test Company",
            status="draft",
            research_depth="standard",
            conflicts_detected=[],
            created_at=datetime.now(),
            last_updated_at=datetime.now(),
        )
        
        response = ProspectDraftResponse.model_validate(draft)
        assert response.id == 1
        assert response.company_name == "Test Company"


class TestProspectDraftListResponse:
    """Tests for ProspectDraftListResponse schema."""
    
    def test_creates_list_response(self):
        """Test that list response can be created."""
        response = ProspectDraftListResponse(items=[], total=0)
        assert response.items == []
        assert response.total == 0


class TestReportCreate:
    """Tests for ReportCreate schema."""
    
    def test_creates_with_required_fields(self):
        """Test that report can be created with required company_name."""
        report = ReportCreate(company_name="Test Company")
        assert report.company_name == "Test Company"
        assert report.research_depth == "standard"
    
    def test_requires_company_name(self):
        """Test that company_name is required."""
        with pytest.raises(ValidationError):
            ReportCreate()
    
    def test_accepts_all_fields(self):
        """Test that all fields are accepted."""
        report = ReportCreate(
            company_name="Full Company",
            company_website="https://full.example.com",
            industry_domain="Finance",
            operating_regions="UAE",
            contact_person="Jane Smith",
            known_business_requirements="Risk assessment",
            research_instructions="Focus on compliance",
            research_depth="detailed",
        )
        assert report.company_name == "Full Company"
        assert report.research_depth == "detailed"


class TestReportUpdate:
    """Tests for ReportUpdate schema."""
    
    def test_creates_empty_update(self):
        """Test that empty update is valid."""
        update = ReportUpdate()
        assert update.company_name is None
    
    def test_accepts_partial_fields(self):
        """Test that partial fields are accepted."""
        update = ReportUpdate(company_name="Updated Name")
        assert update.company_name == "Updated Name"
        assert update.company_website is None


class TestReportSections:
    """Tests for ReportSections schema."""
    
    def test_creates_empty_sections(self):
        """Test that empty sections can be created."""
        sections = ReportSections()
        assert sections.company_profile_topics == []
        assert sections.recommendations == []
        assert sections.final_assessment is None
    
    def test_accepts_all_section_types(self):
        """Test that all section types are accepted."""
        sections = ReportSections(
            company_profile_topics=[
                CompanyProfileTopic(
                    id="cp-1",
                    topic="Background",
                    finding="Test",
                    evidence="Not verified",
                    next_step="Verify",
                )
            ],
            industry_review_dimensions=[],
            global_market_trends=[],
            inferred_requirements=[],
            business_challenges=[],
            solution_assessments=[],
            competitor_review_dimensions=[],
            feasibility_dimensions=[],
            feasibility_dependencies=[],
            risk_review_items=[],
            opportunity_areas=[],
            recommendations=[],
        )
        assert len(sections.company_profile_topics) == 1
        assert sections.company_profile_topics[0].id == "cp-1"


class TestSectionModels:
    """Tests for individual section models."""
    
    def test_company_profile_topic(self):
        """Test CompanyProfileTopic validation."""
        topic = CompanyProfileTopic(
            id="cp-1",
            topic="Background",
            finding="Test finding",
            evidence="Not verified",
            next_step="Verify",
        )
        assert topic.id == "cp-1"
        assert topic.evidence == "Not verified"
    
    def test_company_profile_topic_rejects_invalid_evidence(self):
        """Test that invalid evidence value is rejected."""
        with pytest.raises(ValidationError):
            CompanyProfileTopic(
                id="cp-1",
                topic="Background",
                finding="Test",
                evidence="Invalid value",
                next_step="Verify",
            )
    
    def test_industry_review_dimension(self):
        """Test IndustryReviewDimension validation."""
        dim = IndustryReviewDimension(
            id="ir-1",
            topic="Industry Context",
            finding="Test",
            evidence="Unverified",
            next_step="Verify",
        )
        assert dim.evidence == "Unverified"
    
    def test_global_market_trend(self):
        """Test GlobalMarketTrend validation."""
        trend = GlobalMarketTrend(
            id="gmt-1",
            scope="Global",
            topic="Market Overview",
            finding="Test",
            evidence="Unverified",
            next_step="Verify",
        )
        assert trend.scope == "Global"
    
    def test_global_market_trend_rejects_invalid_scope(self):
        """Test that invalid scope value is rejected."""
        with pytest.raises(ValidationError):
            GlobalMarketTrend(
                id="gmt-1",
                scope="Invalid",
                topic="Test",
                finding="Test",
                evidence="Unverified",
                next_step="Verify",
            )
    
    def test_inferred_requirement(self):
        """Test InferredRequirement validation."""
        req = InferredRequirement(
            id="req-1",
            topic="Scalability",
            basis="Based on requirements",
            status="Unverified",
            next_step="Confirm",
        )
        assert req.status == "Unverified"
    
    def test_business_challenge(self):
        """Test BusinessChallenge validation."""
        challenge = BusinessChallenge(
            id="bc-1",
            topic="Legacy Systems",
            basis="Inferred",
            status="Unverified",
            next_step="Verify",
        )
        assert challenge.topic == "Legacy Systems"
    
    def test_solution_assessment(self):
        """Test SolutionAssessment validation."""
        assessment = SolutionAssessment(
            id="sa-1",
            option_type="Commercial",
            recommendation="Test recommendation",
            suitability="High",
            limitations="Cost",
            assumptions="Budget available",
            advantages="Needs review",
            evidence="Not verified",
        )
        assert assessment.advantages == "Needs review"
        assert assessment.evidence == "Not verified"
    
    def test_solution_assessment_rejects_invalid_advantages(self):
        """Test that invalid advantages value is rejected."""
        with pytest.raises(ValidationError):
            SolutionAssessment(
                id="sa-1",
                option_type="Commercial",
                recommendation="Test",
                suitability="High",
                limitations="Cost",
                assumptions="Budget",
                advantages="Invalid",
                evidence="Not verified",
            )
    
    def test_competitor_review_dimension(self):
        """Test CompetitorReviewDimension validation."""
        dim = CompetitorReviewDimension(
            id="crd-1",
            comparison_area="Direct Competitors",
            finding="Test",
            status="Unverified",
            next_step="Research",
        )
        assert dim.status == "Unverified"
    
    def test_feasibility_dimension(self):
        """Test FeasibilityDimension validation."""
        dim = FeasibilityDimension(
            id="fd-1",
            dimension="Technical",
            assessment="Unknown",
            assumptions="Not assessed",
            information_gap="Needs input",
        )
        assert dim.assessment == "Unknown"
        assert dim.assumptions == "Not assessed"
    
    def test_feasibility_dependency(self):
        """Test FeasibilityDependency validation."""
        dep = FeasibilityDependency(
            id="fdep-1",
            dependency="Infrastructure",
            finding="Test",
            status="Needs confirmation",
            next_step="Assess",
        )
        assert dep.status == "Needs confirmation"
    
    def test_risk_review_item(self):
        """Test RiskReviewItem validation."""
        risk = RiskReviewItem(
            id="rr-1",
            risk_area="Implementation",
            finding="Test",
            status="Needs review",
            next_step="Assess",
        )
        assert risk.status == "Needs review"
    
    def test_opportunity_area(self):
        """Test OpportunityArea validation."""
        opp = OpportunityArea(
            id="oa-1",
            name="Digital Transformation",
            status="Needs confirmation",
            priority="Unranked",
            note="Test note",
        )
        assert opp.priority == "Unranked"
    
    def test_final_assessment(self):
        """Test FinalAssessment validation."""
        assessment = FinalAssessment(
            summary="Test summary",
            limitations="All findings unverified",
            assumptions="Based on provided details",
            unknowns="Market figures need verification",
        )
        assert assessment.summary == "Test summary"
    
    def test_recommendation(self):
        """Test Recommendation validation."""
        rec = Recommendation(
            id="rec-1",
            recommendation="Conduct technical assessment",
            basis="Based on requirements",
            status="Unverified",
        )
        assert rec.status == "Unverified"


class TestReportStats:
    """Tests for ReportStats schema."""
    
    def test_creates_stats(self):
        """Test that stats can be created."""
        stats = ReportStats(
            drafts=5,
            in_progress=3,
            complete=10,
            needs_attention=2,
        )
        assert stats.drafts == 5
        assert stats.in_progress == 3
        assert stats.complete == 10
        assert stats.needs_attention == 2


class TestActivityEventResponse:
    """Tests for ActivityEventResponse schema."""
    
    def test_validates_from_attributes(self):
        """Test that response can be created from ORM model."""
        from datetime import datetime
        from app.models import ActivityEvent
        
        event = ActivityEvent(
            id=1,
            draft_id=1,
            report_id=None,
            title="Draft created",
            text="Test event",
            created_at=datetime.now(),
        )
        
        response = ActivityEventResponse.model_validate(event)
        assert response.id == 1
        assert response.title == "Draft created"
