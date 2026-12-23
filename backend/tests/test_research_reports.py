import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock

from app.main import app
from app.models import ResearchReport, ProspectDraft, ActivityEvent


client = TestClient(app)


class TestListResearchReports:
    """Tests for GET /api/research-reports endpoint."""
    
    def test_returns_empty_list_when_no_reports(self, db_session):
        """Test that empty list is returned when no reports exist."""
        response = client.get("/api/research-reports")
        
        assert response.status_code == 200
        data = response.json()
        assert data["items"] == []
        assert data["total"] == 0
    
    def test_returns_list_of_reports(self, db_session):
        """Test that reports are returned in list."""
        report1 = ResearchReport(company_name="Company A")
        report2 = ResearchReport(company_name="Company B")
        db_session.add_all([report1, report2])
        db_session.commit()
        
        response = client.get("/api/research-reports")
        
        assert response.status_code == 200
        data = response.json()
        assert data["total"] == 2
        assert len(data["items"]) == 2
    
    def test_filters_by_status(self, db_session):
        """Test that reports can be filtered by status."""
        report1 = ResearchReport(company_name="Company A", status="complete")
        report2 = ResearchReport(company_name="Company B", status="in_progress")
        db_session.add_all([report1, report2])
        db_session.commit()
        
        response = client.get("/api/research-reports?status=complete")
        
        assert response.status_code == 200
        data = response.json()
        assert data["total"] == 1
        assert data["items"][0]["company_name"] == "Company A"
    
    def test_searches_by_company_name(self, db_session):
        """Test that reports can be searched by company_name."""
        report1 = ResearchReport(company_name="TechCorp Solutions")
        report2 = ResearchReport(company_name="Finance Partners")
        db_session.add_all([report1, report2])
        db_session.commit()
        
        response = client.get("/api/research-reports?q=TechCorp")
        
        assert response.status_code == 200
        data = response.json()
        assert data["total"] == 1
        assert data["items"][0]["company_name"] == "TechCorp Solutions"
    
    def test_searches_by_operating_regions(self, db_session):
        """Test that reports can be searched by operating_regions."""
        report1 = ResearchReport(company_name="Company A", operating_regions="UAE, Saudi Arabia")
        report2 = ResearchReport(company_name="Company B", operating_regions="Qatar")
        db_session.add_all([report1, report2])
        db_session.commit()
        
        response = client.get("/api/research-reports?q=Saudi")
        
        assert response.status_code == 200
        data = response.json()
        assert data["total"] == 1
        assert data["items"][0]["company_name"] == "Company A"


class TestGetReportStats:
    """Tests for GET /api/research-reports/stats endpoint."""
    
    def test_returns_zero_counts_when_empty(self, db_session):
        """Test that zero counts are returned when no reports exist."""
        response = client.get("/api/research-reports/stats")
        
        assert response.status_code == 200
        data = response.json()
        assert data["drafts"] == 0
        assert data["in_progress"] == 0
        assert data["complete"] == 0
        assert data["needs_attention"] == 0
    
    def test_returns_correct_counts(self, db_session):
        """Test that correct counts are returned for reports and drafts."""
        draft1 = ProspectDraft(company_name="Draft A", status="draft")
        draft2 = ProspectDraft(company_name="Draft B", status="draft")
        report1 = ResearchReport(company_name="Report A", status="complete")
        report2 = ResearchReport(company_name="Report B", status="in_progress")
        report3 = ResearchReport(company_name="Report C", status="needs_attention")
        
        db_session.add_all([draft1, draft2, report1, report2, report3])
        db_session.commit()
        
        response = client.get("/api/research-reports/stats")
        
        assert response.status_code == 200
        data = response.json()
        assert data["drafts"] == 2
        assert data["in_progress"] == 1
        assert data["complete"] == 1
        assert data["needs_attention"] == 1


class TestCreateResearchReport:
    """Tests for POST /api/research-reports endpoint."""
    
    def test_creates_report_with_required_fields(self, db_session):
        """Test that report is created with required company_name."""
        response = client.post(
            "/api/research-reports",
            json={
                "company_name": "Test Company",
            },
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data["company_name"] == "Test Company"
        assert data["status"] == "in_progress"
        assert "id" in data
    
    def test_creates_report_with_all_fields(self, db_session):
        """Test that report is created with all fields."""
        response = client.post(
            "/api/research-reports",
            json={
                "company_name": "Full Company",
                "company_website": "https://full.example.com",
                "industry_domain": "Finance",
                "operating_regions": "UAE",
                "contact_person": "Jane Smith",
                "known_business_requirements": "Risk assessment",
                "research_instructions": "Focus on compliance",
                "research_depth": "detailed",
            },
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data["company_name"] == "Full Company"
        assert data["company_website"] == "https://full.example.com"
        assert data["research_depth"] == "detailed"
    
    def test_requires_company_name(self, db_session):
        """Test that company_name is required."""
        response = client.post(
            "/api/research-reports",
            json={
                "industry_domain": "Technology",
            },
        )
        
        assert response.status_code == 422


class TestGetResearchReport:
    """Tests for GET /api/research-reports/{report_id} endpoint."""
    
    def test_returns_report_by_id(self, db_session):
        """Test that report is returned by ID."""
        report = ResearchReport(company_name="Test Company")
        db_session.add(report)
        db_session.commit()
        
        response = client.get(f"/api/research-reports/{report.id}")
        
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == report.id
        assert data["company_name"] == "Test Company"
    
    def test_returns_404_for_nonexistent_report(self, db_session):
        """Test that 404 is returned for nonexistent report ID."""
        response = client.get("/api/research-reports/99999")
        
        assert response.status_code == 404
    
    def test_returns_report_with_sections(self, db_session):
        """Test that report includes report_sections."""
        sections = {
            "company_profile_topics": [
                {"id": "cp-1", "topic": "Background", "finding": "Test", "evidence": "Not verified", "next_step": "Verify"}
            ]
        }
        report = ResearchReport(company_name="Test Company", report_sections=sections)
        db_session.add(report)
        db_session.commit()
        
        response = client.get(f"/api/research-reports/{report.id}")
        
        assert response.status_code == 200
        data = response.json()
        assert "report_sections" in data
        assert data["report_sections"]["company_profile_topics"][0]["id"] == "cp-1"


class TestUpdateResearchReport:
    """Tests for PUT /api/research-reports/{report_id} endpoint."""
    
    def test_updates_report_fields(self, db_session):
        """Test that report fields are updated."""
        report = ResearchReport(company_name="Original Name")
        db_session.add(report)
        db_session.commit()
        
        response = client.put(
            f"/api/research-reports/{report.id}",
            json={
                "company_name": "Updated Name",
                "industry_domain": "Updated Industry",
            },
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["company_name"] == "Updated Name"
        assert data["industry_domain"] == "Updated Industry"
    
    def test_returns_404_for_nonexistent_report(self, db_session):
        """Test that 404 is returned for nonexistent report ID."""
        response = client.put(
            "/api/research-reports/99999",
            json={"company_name": "Test"},
        )
        
        assert response.status_code == 404


class TestDeleteResearchReport:
    """Tests for DELETE /api/research-reports/{report_id} endpoint."""
    
    def test_deletes_report(self, db_session):
        """Test that report is deleted."""
        report = ResearchReport(company_name="To Delete")
        db_session.add(report)
        db_session.commit()
        report_id = report.id
        
        response = client.delete(f"/api/research-reports/{report_id}")
        
        assert response.status_code == 204
        
        # Verify report is deleted
        deleted = db_session.get(ResearchReport, report_id)
        assert deleted is None
    
    def test_returns_404_for_nonexistent_report(self, db_session):
        """Test that 404 is returned for nonexistent report ID."""
        response = client.delete("/api/research-reports/99999")
        
        assert response.status_code == 404


class TestRegenerateReport:
    """Tests for POST /api/research-reports/{report_id}/generate endpoint."""
    
    def test_regenerates_report_sections(self, db_session):
        """Test that report sections are regenerated."""
        report = ResearchReport(company_name="Test Company")
        db_session.add(report)
        db_session.commit()
        
        mock_sections = {
            "company_profile_topics": [
                {"id": "cp-1", "topic": "Background", "finding": "Updated", "evidence": "Not verified", "next_step": "Verify"}
            ],
            "recommendations": [],
        }
        
        with patch(
            "app.routers.research_reports.generate_report_sections",
            return_value=mock_sections,
        ):
            response = client.post(f"/api/research-reports/{report.id}/generate")
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "complete"
    
    def test_returns_404_for_nonexistent_report(self, db_session):
        """Test that 404 is returned for nonexistent report ID."""
        with patch(
            "app.routers.research_reports.generate_report_sections",
            return_value={},
        ):
            response = client.post("/api/research-reports/99999/generate")
        
        assert response.status_code == 404
    
    def test_returns_503_when_ai_unavailable(self, db_session):
        """Test that 503 is returned when AI service is unavailable."""
        from fastapi import HTTPException
        
        report = ResearchReport(company_name="Test Company")
        db_session.add(report)
        db_session.commit()
        
        with patch(
            "app.routers.research_reports.generate_report_sections",
            side_effect=HTTPException(status_code=503, detail="AI service unavailable"),
        ):
            response = client.post(f"/api/research-reports/{report.id}/generate")
        
        assert response.status_code == 503


class TestUpdateReviewStatus:
    """Tests for PATCH /api/research-reports/{report_id}/review-status endpoint."""
    
    def test_updates_review_status(self, db_session):
        """Test that review status is updated."""
        report = ResearchReport(company_name="Test Company")
        db_session.add(report)
        db_session.commit()
        
        response = client.patch(
            f"/api/research-reports/{report.id}/review-status",
            json={"review_status": "company profile needs confirmation"},
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["review_status"] == "company profile needs confirmation"
    
    def test_rejects_invalid_review_status(self, db_session):
        """Test that invalid review_status is rejected."""
        report = ResearchReport(company_name="Test Company")
        db_session.add(report)
        db_session.commit()
        
        response = client.patch(
            f"/api/research-reports/{report.id}/review-status",
            json={"review_status": "invalid status"},
        )
        
        assert response.status_code == 422
    
    def test_returns_404_for_nonexistent_report(self, db_session):
        """Test that 404 is returned for nonexistent report ID."""
        response = client.patch(
            "/api/research-reports/99999/review-status",
            json={"review_status": "none"},
        )
        
        assert response.status_code == 404


class TestGetReportActivity:
    """Tests for GET /api/research-reports/{report_id}/activity endpoint."""
    
    def test_returns_activity_events(self, db_session):
        """Test that activity events are returned for a report."""
        report = ResearchReport(company_name="Test Company")
        db_session.add(report)
        db_session.commit()
        
        event1 = ActivityEvent(report_id=report.id, title="Report created", text="Created")
        event2 = ActivityEvent(report_id=report.id, title="Report updated", text="Updated")
        db_session.add_all([event1, event2])
        db_session.commit()
        
        response = client.get(f"/api/research-reports/{report.id}/activity")
        
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2
    
    def test_returns_empty_list_when_no_events(self, db_session):
        """Test that empty list is returned when no events exist."""
        report = ResearchReport(company_name="Test Company")
        db_session.add(report)
        db_session.commit()
        
        response = client.get(f"/api/research-reports/{report.id}/activity")
        
        assert response.status_code == 200
        assert response.json() == []
    
    def test_returns_404_for_nonexistent_report(self, db_session):
        """Test that 404 is returned for nonexistent report ID."""
        response = client.get("/api/research-reports/99999/activity")
        
        assert response.status_code == 404
