import json
import logging
from typing import Any

import boto3
from botocore.exceptions import ClientError
from fastapi import HTTPException

from secretsmanager import get_secret, get_aws_region

logger = logging.getLogger(__name__)


def get_bedrock_client():
    """Create a Bedrock runtime client."""
    region = get_aws_region()
    return boto3.client("bedrock-runtime", region_name=region)


def generate_report_sections(
    company_name: str | None,
    company_website: str | None,
    industry_domain: str | None,
    operating_regions: str | None,
    contact_person: str | None,
    known_business_requirements: str | None,
    research_instructions: str | None,
    research_depth: str,
) -> dict[str, Any]:
    """Generate research report sections using AWS Bedrock.
    
    Args:
        company_name: Company name
        company_website: Company website URL
        industry_domain: Industry or domain
        operating_regions: Countries or regions of operation
        contact_person: Contact person (optional)
        known_business_requirements: Known requirements (optional)
        research_instructions: Additional research instructions (optional)
        research_depth: Research depth level (standard/detailed)
        
    Returns:
        Dictionary containing structured report sections
        
    Raises:
        HTTPException: 503 if Bedrock is unavailable or not configured
    """
    model_id = get_secret("BEDROCK_MODEL_ID")
    if not model_id:
        logger.error("BEDROCK_MODEL_ID not configured")
        raise HTTPException(
            status_code=503,
            detail="AI service not configured. BEDROCK_MODEL_ID not available."
        )
    
    # Build the prompt for report generation
    prompt = _build_report_prompt(
        company_name=company_name,
        company_website=company_website,
        industry_domain=industry_domain,
        operating_regions=operating_regions,
        contact_person=contact_person,
        known_business_requirements=known_business_requirements,
        research_instructions=research_instructions,
        research_depth=research_depth,
    )
    
    try:
        client = get_bedrock_client()
        response = client.converse(
            modelId=model_id,
            messages=[
                {
                    "role": "user",
                    "content": [{"text": prompt}]
                }
            ],
            inferenceConfig={
                "maxTokens": 4096,
                "temperature": 0.7,
            }
        )
        
        # Extract text response
        text_response = response["output"]["message"]["content"][0]["text"]
        
        # Parse JSON from response (strip code fences if present)
        sections = _parse_json_response(text_response)
        
        return sections
        
    except ClientError as e:
        error_code = e.response.get("Error", {}).get("Code", "Unknown")
        logger.exception("Bedrock API error: %s", error_code)
        raise HTTPException(
            status_code=503,
            detail=f"AI service error: {error_code}. Please try again later."
        )
    except Exception as e:
        logger.exception("Bedrock call failed: %s", e)
        raise HTTPException(
            status_code=503,
            detail="AI service unavailable. Please try again later."
        )


def _build_report_prompt(
    company_name: str | None,
    company_website: str | None,
    industry_domain: str | None,
    operating_regions: str | None,
    contact_person: str | None,
    known_business_requirements: str | None,
    research_instructions: str | None,
    research_depth: str,
) -> str:
    """Build the prompt for report generation."""
    company_identifier = company_name or company_website or "Unknown Company"
    
    prompt = f"""Generate a structured research report for the following prospect. Return ONLY valid JSON with no additional text.

PROSPECT DETAILS:
- Company: {company_identifier}
- Website: {company_website or 'Not provided'}
- Industry/Domain: {industry_domain or 'Not provided'}
- Operating Regions: {operating_regions or 'Not provided'}
- Contact Person: {contact_person or 'Not provided'}
- Known Business Requirements: {known_business_requirements or 'Not provided'}
- Research Instructions: {research_instructions or 'Not provided'}
- Research Depth: {research_depth}

IMPORTANT RULES:
1. All findings must be labeled as "Unverified" or "Not verified" since no live research is performed.
2. Do NOT invent specific market figures, financial data, or verified citations.
3. Mark unavailable information as "Unavailable" or "Not verified".
4. Focus analysis on the operating regions provided while including global context.
5. Draw business opportunities only from: website/application development, AI-powered solutions, business process automation, enterprise software, data analytics and reporting, cloud infrastructure and migration, system integration, digital transformation, and custom software development.

Return a JSON object with this exact structure:
{{
  "company_profile_topics": [
    {{"id": "cp-1", "topic": "Company Background", "finding": "...", "evidence": "Not verified", "next_step": "Verify company history and background"}},
    {{"id": "cp-2", "topic": "Products and Services", "finding": "...", "evidence": "Not verified", "next_step": "Verify product/service offerings"}},
    {{"id": "cp-3", "topic": "Business Model", "finding": "...", "evidence": "Not verified", "next_step": "Verify business model"}},
    {{"id": "cp-4", "topic": "Digital Presence", "finding": "...", "evidence": "Not verified", "next_step": "Verify digital presence"}}
  ],
  "industry_review_dimensions": [
    {{"id": "ir-1", "topic": "Industry Context", "finding": "...", "evidence": "Unverified", "next_step": "Verify industry trends"}},
    {{"id": "ir-2", "topic": "Industry Challenges", "finding": "...", "evidence": "Unverified", "next_step": "Verify industry challenges"}},
    {{"id": "ir-3", "topic": "Customer Expectations", "finding": "...", "evidence": "Unverified", "next_step": "Verify customer expectations"}},
    {{"id": "ir-4", "topic": "Emerging Technologies", "finding": "...", "evidence": "Unverified", "next_step": "Verify technology trends"}}
  ],
  "global_market_trends": [
    {{"id": "gmt-1", "scope": "Global", "topic": "Market Overview", "finding": "...", "evidence": "Unverified", "next_step": "Verify global market trends"}},
    {{"id": "gmt-2", "scope": "Operating regions", "topic": "Regional Considerations", "finding": "...", "evidence": "Unverified", "next_step": "Verify regional market conditions"}}
  ],
  "inferred_requirements": [
    {{"id": "req-1", "topic": "Potential Requirement", "finding": "...", "basis": "...", "status": "Unverified", "next_step": "Confirm requirement with prospect"}}
  ],
  "business_challenges": [
    {{"id": "bc-1", "topic": "Operational Efficiency", "basis": "...", "status": "Unverified", "next_step": "Verify operational challenges"}},
    {{"id": "bc-2", "topic": "Technology Gaps", "basis": "...", "status": "Unverified", "next_step": "Verify technology needs"}}
  ],
  "solution_assessments": [
    {{"id": "sa-1", "option_type": "Commercial", "recommendation": "...", "suitability": "...", "limitations": "...", "assumptions": "...", "advantages": "Needs review", "evidence": "Not verified"}},
    {{"id": "sa-2", "option_type": "Open-source", "recommendation": "...", "suitability": "...", "limitations": "...", "assumptions": "...", "advantages": "Needs review", "evidence": "Not verified"}}
  ],
  "competitor_review_dimensions": [
    {{"id": "crd-1", "comparison_area": "Direct Competitors", "finding": "...", "status": "Unverified", "next_step": "Research direct competitors"}},
    {{"id": "crd-2", "comparison_area": "Indirect Competitors", "finding": "...", "status": "Unverified", "next_step": "Research indirect competitors"}}
  ],
  "feasibility_dimensions": [
    {{"id": "fd-1", "dimension": "Technical", "assessment": "Unknown", "assumptions": "Not assessed", "information_gap": "Needs input"}},
    {{"id": "fd-2", "dimension": "Financial", "assessment": "Unknown", "assumptions": "No budget estimate", "information_gap": "Needs known constraints"}},
    {{"id": "fd-3", "dimension": "Operational", "assessment": "Unknown", "assumptions": "Not assessed", "information_gap": "Needs input"}}
  ],
  "feasibility_dependencies": [
    {{"id": "fdep-1", "dependency": "Technical Infrastructure", "finding": "...", "status": "Needs confirmation", "next_step": "Assess technical requirements"}}
  ],
  "risk_review_items": [
    {{"id": "rr-1", "risk_area": "Implementation Risk", "finding": "...", "status": "Unverified", "next_step": "Assess implementation risks"}},
    {{"id": "rr-2", "risk_area": "Technology Risk", "finding": "...", "status": "Needs review", "next_step": "Review technology risks"}}
  ],
  "opportunity_areas": [
    {{"id": "oa-1", "name": "Digital Transformation", "status": "Needs confirmation", "priority": "Unranked", "note": "..."}},
    {{"id": "oa-2", "name": "AI and Automation", "status": "Needs confirmation", "priority": "Unranked", "note": "..."}}
  ],
  "final_assessment": {{
    "summary": "...",
    "limitations": "All findings are unverified and require external research.",
    "assumptions": "Analysis based on provided prospect details only.",
    "unknowns": "Market figures, financial data, and competitor details require verification."
  }},
  "recommendations": [
    {{"id": "rec-1", "recommendation": "...", "basis": "...", "status": "Unverified"}}
  ]
}}"""
    return prompt


def _parse_json_response(text: str) -> dict[str, Any]:
    """Parse JSON from response, stripping code fences if present."""
    # Strip code fences if present
    text = text.strip()
    if text.startswith("```json"):
        text = text[7:]
    elif text.startswith("```"):
        text = text[3:]
    if text.endswith("```"):
        text = text[:-3]
    text = text.strip()
    
    try:
        return json.loads(text)
    except json.JSONDecodeError as e:
            logger.error("Failed to parse JSON response: %s", e)
            # Return empty sections on parse failure
            return _get_empty_sections()


def _get_empty_sections() -> dict[str, Any]:
    """Return empty report sections structure."""
    return {
        "company_profile_topics": [],
        "industry_review_dimensions": [],
        "global_market_trends": [],
        "inferred_requirements": [],
        "business_challenges": [],
        "solution_assessments": [],
        "competitor_review_dimensions": [],
        "feasibility_dimensions": [],
        "feasibility_dependencies": [],
        "risk_review_items": [],
        "opportunity_areas": [],
        "final_assessment": None,
        "recommendations": [],
    }
