import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock

from app.main import app
from app.models import ProspectDraft, ActivityEvent


client = TestClient(app)


class TestListProspectDrafts:
    """Tests for GET /api/prospect-drafts endpoint."""
    
    def test_returns_empty_list_when_no_drafts(self, db_session):
        """Test that empty list is returned when no drafts exist."""
        response = client.get("/api/prospect-drafts")
        
        assert response.status_code == 200
        data = response.json()
        assert data["items"] == []
        assert data["total"] == 0
    
    def test_returns_list_of_drafts(self, db_session):
        """Test that drafts are returned in list."""
        draft1 = ProspectDraft(company_name="Company A")
        draft2 = ProspectDraft(company_name="Company B")
        db_session.add_all([draft1, draft2])
        db_session.commit()
        
        response = client.get("/api/prospect-drafts")
        
        assert response.status_code == 200
        data = response.json()
        assert data["total"] == 2
        assert len(data["items"]) == 2
        names = [item["company_name"] for item in data["items"]]
        assert "Company A" in names
        assert "Company B" in names
    
    def test_filters_by_status(self, db_session):
        """Test that drafts can be filtered by status."""
        draft1 = ProspectDraft(company_name="Company A", status="draft")
        draft2 = ProspectDraft(company_name="Company B", status="submitted")
        db_session.add_all([draft1, draft2])
        db_session.commit()
        
        response = client.get("/api/prospect-drafts?status=draft")
        
        assert response.status_code == 200
        data = response.json()
        assert data["total"] == 1
        assert data["items"][0]["company_name"] == "Company A"


class TestCreateProspectDraft:
    """Tests for POST /api/prospect-drafts endpoint."""
    
    def test_creates_draft_with_company_name(self, db_session):
        """Test that draft is created with company_name."""
        response = client.post(
            "/api/prospect-drafts",
            json={
                "company_name": "Test Company",
                "industry_domain": "Technology",
            },
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data["company_name"] == "Test Company"
        assert data["industry_domain"] == "Technology"
        assert data["status"] == "draft"
        assert data["research_depth"] == "standard"
        assert "id" in data
    
    def test_creates_draft_with_company_website(self, db_session):
        """Test that draft is created with company_website only."""
        response = client.post(
            "/api/prospect-drafts",
            json={
                "company_website": "https://test.example.com",
            },
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data["company_website"] == "https://test.example.com"
        assert data["status"] == "draft"
    
    def test_rejects_draft_without_company_identifier(self, db_session):
        """Test that 422 is returned when neither company_name nor company_website provided."""
        response = client.post(
            "/api/prospect-drafts",
            json={
                "industry_domain": "Technology",
            },
        )
        
        assert response.status_code == 422
    
    def test_creates_draft_with_all_fields(self, db_session):
        """Test that draft is created with all fields."""
        response = client.post(
            "/api/prospect-drafts",
            json={
                "company_name": "Full Company",
                "company_website": "https://full.example.com",
                "industry_domain": "Finance",
                "operating_regions": "UAE, Saudi Arabia",
                "contact_person": "John Doe",
                "known_business_requirements": "Custom ERP system",
                "research_instructions": "Focus on scalability",
                "research_depth": "detailed",
            },
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data["company_name"] == "Full Company"
        assert data["company_website"] == "https://full.example.com"
        assert data["industry_domain"] == "Finance"
        assert data["operating_regions"] == "UAE, Saudi Arabia"
        assert data["contact_person"] == "John Doe"
        assert data["known_business_requirements"] == "Custom ERP system"
        assert data["research_instructions"] == "Focus on scalability"
        assert data["research_depth"] == "detailed"
    
    def test_logs_activity_event_on_create(self, db_session):
        """Test that activity event is logged when draft is created."""
        response = client.post(
            "/api/prospect-drafts",
            json={"company_name": "Activity Test Company"},
        )
        
        assert response.status_code == 201
        draft_id = response.json()["id"]
        
        # Check activity event was created
        events = db_session.query(ActivityEvent).filter(
            ActivityEvent.draft_id == draft_id
        ).all()
        assert len(events) >= 1
        assert events[0].title == "Draft created"


class TestGetProspectDraft:
    """Tests for GET /api/prospect-drafts/{draft_id} endpoint."""
    
    def test_returns_draft_by_id(self, db_session):
        """Test that draft is returned by ID."""
        draft = ProspectDraft(company_name="Test Company")
        db_session.add(draft)
        db_session.commit()
        
        response = client.get(f"/api/prospect-drafts/{draft.id}")
        
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == draft.id
        assert data["company_name"] == "Test Company"
    
    def test_returns_404_for_nonexistent_draft(self, db_session):
        """Test that 404 is returned for nonexistent draft ID."""
        response = client.get("/api/prospect-drafts/99999")
        
        assert response.status_code == 404
        assert "not found" in response.json()["detail"].lower()


class TestUpdateProspectDraft:
    """Tests for PUT /api/prospect-drafts/{draft_id} endpoint."""
    
    def test_updates_draft_fields(self, db_session):
        """Test that draft fields are updated."""
        draft = ProspectDraft(company_name="Original Name")
        db_session.add(draft)
        db_session.commit()
        
        response = client.put(
            f"/api/prospect-drafts/{draft.id}",
            json={
                "company_name": "Updated Name",
                "industry_domain": "Updated Industry",
            },
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["company_name"] == "Updated Name"
        assert data["industry_domain"] == "Updated Industry"
    
    def test_returns_404_for_nonexistent_draft(self, db_session):
        """Test that 404 is returned for nonexistent draft ID."""
        response = client.put(
            "/api/prospect-drafts/99999",
            json={"company_name": "Test"},
        )
        
        assert response.status_code == 404
    
    def test_rejects_update_without_company_identifier(self, db_session):
        """Test that 422 is returned when neither company_name nor company_website provided."""
        draft = ProspectDraft(company_name="Test Company")
        db_session.add(draft)
        db_session.commit()
        
        response = client.put(
            f"/api/prospect-drafts/{draft.id}",
            json={"industry_domain": "Technology"},
        )
        
        assert response.status_code == 422


class TestDeleteProspectDraft:
    """Tests for DELETE /api/prospect-drafts/{draft_id} endpoint."""
    
    def test_deletes_draft(self, db_session):
        """Test that draft is deleted."""
        draft = ProspectDraft(company_name="To Delete")
        db_session.add(draft)
        db_session.commit()
        draft_id = draft.id
        
        response = client.delete(f"/api/prospect-drafts/{draft_id}")
        
        assert response.status_code == 204
        
        # Verify draft is deleted
        deleted = db_session.get(ProspectDraft, draft_id)
        assert deleted is None
    
    def test_returns_404_for_nonexistent_draft(self, db_session):
        """Test that 404 is returned for nonexistent draft ID."""
        response = client.delete("/api/prospect-drafts/99999")
        
        assert response.status_code == 404


class TestGetDraftActivity:
    """Tests for GET /api/prospect-drafts/{draft_id}/activity endpoint."""
    
    def test_returns_activity_events(self, db_session):
        """Test that activity events are returned for a draft."""
        draft = ProspectDraft(company_name="Test Company")
        db_session.add(draft)
        db_session.commit()
        
        event1 = ActivityEvent(draft_id=draft.id, title="Draft created", text="Created")
        event2 = ActivityEvent(draft_id=draft.id, title="Draft updated", text="Updated")
        db_session.add_all([event1, event2])
        db_session.commit()
        
        response = client.get(f"/api/prospect-drafts/{draft.id}/activity")
        
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2
        titles = [e["title"] for e in data]
        assert "Draft created" in titles
        assert "Draft updated" in titles
    
    def test_returns_empty_list_when_no_events(self, db_session):
        """Test that empty list is returned when no events exist."""
        draft = ProspectDraft(company_name="Test Company")
        db_session.add(draft)
        db_session.commit()
        
        response = client.get(f"/api/prospect-drafts/{draft.id}/activity")
        
        assert response.status_code == 200
        assert response.json() == []
    
    def test_returns_404_for_nonexistent_draft(self, db_session):
        """Test that 404 is returned for nonexistent draft ID."""
        response = client.get("/api/prospect-drafts/99999/activity")
        
        assert response.status_code == 404


class TestGenerateReportFromDraft:
    """Tests for POST /api/prospect-drafts/{draft_id}/generate endpoint."""
    
    def test_generates_report_successfully(self, db_session):
        """Test that report is generated from draft."""
        draft = ProspectDraft(
            company_name="Test Company",
            company_website="https://test.example.com",
            industry_domain="Technology",
            operating_regions="UAE",
        )
        db_session.add(draft)
        db_session.commit()
        
        mock_sections = {
            "company_profile_topics": [],
            "recommendations": [],
        }
        
        with patch(
            "app.routers.prospect_drafts.generate_report_sections",
            return_value=mock_sections,
        ):
            response = client.post(f"/api/prospect-drafts/{draft.id}/generate")
        
        assert response.status_code == 201
        data = response.json()
        assert data["company_name"] == "Test Company"
        assert data["status"] == "complete"
        assert "id" in data
    
    def test_returns_404_for_nonexistent_draft(self, db_session):
        """Test that 404 is returned for nonexistent draft ID."""
        with patch(
            "app.routers.prospect_drafts.generate_report_sections",
            return_value={},
        ):
            response = client.post("/api/prospect-drafts/99999/generate")
        
        assert response.status_code == 404
    
    def test_returns_503_when_ai_unavailable(self, db_session):
        """Test that 503 is returned when AI service is unavailable."""
        from fastapi import HTTPException
        
        draft = ProspectDraft(company_name="Test Company")
        db_session.add(draft)
        db_session.commit()
        
        with patch(
            "app.routers.prospect_drafts.generate_report_sections",
            side_effect=HTTPException(status_code=503, detail="AI service unavailable"),
        ):
            response = client.post(f"/api/prospect-drafts/{draft.id}/generate")
        
        assert response.status_code == 503
