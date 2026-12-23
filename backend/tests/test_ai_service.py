import pytest
from unittest.mock import MagicMock, patch
from fastapi import HTTPException

from app.services.ai_service import (
    generate_report_sections,
    _parse_json_response,
    _get_empty_sections,
)


class TestGenerateReportSections:
    """Tests for generate_report_sections function."""
    
    def test_returns_503_when_model_id_not_configured(self):
        """Test that 503 is raised when BEDROCK_MODEL_ID is not configured."""
        with patch("app.services.ai_service.get_secret", return_value=None):
            with pytest.raises(HTTPException) as exc_info:
                generate_report_sections(
                    company_name="Test Company",
                    company_website="https://test.example.com",
                    industry_domain="Technology",
                    operating_regions="UAE",
                    contact_person="John Doe",
                    known_business_requirements="Custom software",
                    research_instructions="Focus on scalability",
                    research_depth="standard",
                )
            
            assert exc_info.value.status_code == 503
            assert "AI service not configured" in exc_info.value.detail
    
    def test_returns_503_on_bedrock_client_error(self):
        """Test that 503 is raised when Bedrock returns a client error."""
        from botocore.exceptions import ClientError
        
        mock_client = MagicMock()
        mock_client.converse.side_effect = ClientError(
            {"Error": {"Code": "ValidationException", "Message": "Invalid request"}},
            "Converse"
        )
        
        with patch("app.services.ai_service.get_secret", return_value="test-model-id"):
            with patch("app.services.ai_service.get_bedrock_client", return_value=mock_client):
                with pytest.raises(HTTPException) as exc_info:
                    generate_report_sections(
                        company_name="Test Company",
                        company_website="https://test.example.com",
                        industry_domain="Technology",
                        operating_regions="UAE",
                        contact_person=None,
                        known_business_requirements=None,
                        research_instructions=None,
                        research_depth="standard",
                    )
                
                assert exc_info.value.status_code == 503
                assert "AI service error" in exc_info.value.detail
    
    def test_returns_parsed_sections_on_success(self):
        """Test that parsed sections are returned on successful Bedrock call."""
        mock_response = {
            "output": {
                "message": {
                    "content": [
                        {"text": '{"company_profile_topics": [], "recommendations": []}'}
                    ]
                }
            }
        }
        
        mock_client = MagicMock()
        mock_client.converse.return_value = mock_response
        
        with patch("app.services.ai_service.get_secret", return_value="test-model-id"):
            with patch("app.services.ai_service.get_bedrock_client", return_value=mock_client):
                result = generate_report_sections(
                    company_name="Test Company",
                    company_website="https://test.example.com",
                    industry_domain="Technology",
                    operating_regions="UAE",
                    contact_person=None,
                    known_business_requirements=None,
                    research_instructions=None,
                    research_depth="standard",
                )
                
                assert isinstance(result, dict)
                assert "company_profile_topics" in result
                mock_client.converse.assert_called_once()
    
    def test_strips_code_fences_from_response(self):
        """Test that code fences are stripped from Bedrock response."""
        mock_response = {
            "output": {
                "message": {
                    "content": [
                        {"text": '```json\n{"company_profile_topics": []}\n```'}
                    ]
                }
            }
        }
        
        mock_client = MagicMock()
        mock_client.converse.return_value = mock_response
        
        with patch("app.services.ai_service.get_secret", return_value="test-model-id"):
            with patch("app.services.ai_service.get_bedrock_client", return_value=mock_client):
                result = generate_report_sections(
                    company_name="Test Company",
                    company_website=None,
                    industry_domain=None,
                    operating_regions=None,
                    contact_person=None,
                    known_business_requirements=None,
                    research_instructions=None,
                    research_depth="standard",
                )
                
                assert isinstance(result, dict)
                assert result == {"company_profile_topics": []}


class TestParseJsonResponse:
    """Tests for _parse_json_response function."""
    
    def test_parses_valid_json(self):
        """Test that valid JSON is parsed correctly."""
        text = '{"key": "value", "number": 42}'
        result = _parse_json_response(text)
        assert result == {"key": "value", "number": 42}
    
    def test_strips_json_code_fence(self):
        """Test that ```json fences are stripped."""
        text = '```json\n{"key": "value"}\n```'
        result = _parse_json_response(text)
        assert result == {"key": "value"}
    
    def test_strips_plain_code_fence(self):
        """Test that plain ``` fences are stripped."""
        text = '```\n{"key": "value"}\n```'
        result = _parse_json_response(text)
        assert result == {"key": "value"}
    
    def test_returns_empty_sections_on_invalid_json(self):
        """Test that empty sections are returned for invalid JSON."""
        text = 'not valid json at all'
        result = _parse_json_response(text)
        assert result == _get_empty_sections()


class TestGetEmptySections:
    """Tests for _get_empty_sections function."""
    
    def test_returns_all_section_keys(self):
        """Test that all expected section keys are present."""
        result = _get_empty_sections()
        
        expected_keys = [
            "company_profile_topics",
            "industry_review_dimensions",
            "global_market_trends",
            "inferred_requirements",
            "business_challenges",
            "solution_assessments",
            "competitor_review_dimensions",
            "feasibility_dimensions",
            "feasibility_dependencies",
            "risk_review_items",
            "opportunity_areas",
            "final_assessment",
            "recommendations",
        ]
        
        for key in expected_keys:
            assert key in result
    
    def test_list_sections_are_empty_lists(self):
        """Test that list sections are empty lists."""
        result = _get_empty_sections()
        
        list_keys = [
            "company_profile_topics",
            "industry_review_dimensions",
            "global_market_trends",
            "inferred_requirements",
            "business_challenges",
            "solution_assessments",
            "competitor_review_dimensions",
            "feasibility_dimensions",
            "feasibility_dependencies",
            "risk_review_items",
            "opportunity_areas",
            "recommendations",
        ]
        
        for key in list_keys:
            assert result[key] == []
    
    def test_final_assessment_is_none(self):
        """Test that final_assessment is None."""
        result = _get_empty_sections()
        assert result["final_assessment"] is None
