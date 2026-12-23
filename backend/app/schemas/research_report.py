from pydantic import ConfigDict
from datetime import datetime
from typing import Optional, List, Literal, Any, Dict

from pydantic import BaseModel, Field, field_validator, model_validator
from pydantic import field_validator as field_validator
# AGENTIC_SDLC_LENIENT_RESPONSE: output models take the database's values in
# the type they declare. Pydantic v2 refuses a date / number / UUID for a `str`
# field, 2.5 for an `int`, a timestamp for a `date`, JSON text for a list or a
# dict; PostgreSQL hands back Decimal and timezone-aware datetimes where SQLite
# did not. Each of those was a 500 on a GET. Request models are not touched.
def _agentic_lenient_value(cls, name, value):
    import datetime as _dt
    import decimal as _decimal
    import enum as _enum
    import json as _json
    import types as _types
    import typing as _typing
    import uuid as _uuid

    if value is None:
        return value
    field = getattr(cls, "model_fields", {}).get(name)
    if field is None:
        return value
    target = field.annotation
    if _typing.get_origin(target) in (_typing.Union, getattr(_types, "UnionType", None)):
        options = [a for a in _typing.get_args(target) if a is not type(None)]
        if len(options) != 1:
            return value
        target = options[0]
    origin = _typing.get_origin(target) or target
    try:
        if target is str and not isinstance(value, str):
            if isinstance(value, _enum.Enum):
                value = value.value
            if isinstance(value, (_dt.date, _dt.time)):
                return value.isoformat()
            if isinstance(value, (int, float, _decimal.Decimal, _uuid.UUID)) and not isinstance(value, bool):
                return str(value)
            return value
        if target is int and isinstance(value, (float, _decimal.Decimal)) and not isinstance(value, bool):
            return int(round(value))
        if target is _dt.date and isinstance(value, _dt.datetime):
            return value.date()
        if target is _dt.datetime and isinstance(value, _dt.date) and not isinstance(value, _dt.datetime):
            return _dt.datetime.combine(value, _dt.time())
        if origin in (list, tuple, set) and isinstance(value, str):
            parsed = _json.loads(value)
            return parsed if isinstance(parsed, list) else value
        if origin is dict and isinstance(value, str):
            parsed = _json.loads(value)
            return parsed if isinstance(parsed, dict) else value
    except Exception:
        return value
    return value


class ConflictItem(BaseModel):
    """Schema for detected conflict items."""
    model_config = ConfigDict(from_attributes=True)
    field: str
    message: str


class ReportCreate(BaseModel):
    """Schema for creating a research report directly."""
    model_config = ConfigDict(from_attributes=True)
    company_name: str = Field(..., max_length=255)
    company_website: Optional[str] = Field(None, max_length=500)
    industry_domain: Optional[str] = Field(None, max_length=255)
    operating_regions: Optional[str] = None
    contact_person: Optional[str] = Field(None, max_length=255)
    known_business_requirements: Optional[str] = None
    research_instructions: Optional[str] = None
    research_depth: Literal["standard", "detailed"] = Field(default="standard")


class ReportUpdate(BaseModel):
    """Schema for updating prospect details on a research report."""
    model_config = ConfigDict(from_attributes=True)
    company_name: Optional[str] = Field(None, max_length=255)
    company_website: Optional[str] = Field(None, max_length=500)
    industry_domain: Optional[str] = Field(None, max_length=255)
    operating_regions: Optional[str] = None
    contact_person: Optional[str] = Field(None, max_length=255)
    known_business_requirements: Optional[str] = None
    research_instructions: Optional[str] = None


class CompanyProfileTopic(BaseModel):
    """Schema for company profile topic."""
    model_config = ConfigDict(from_attributes=True)
    id: Optional[str] = None
    topic: Optional[str] = None
    finding: Optional[str] = None
    evidence: Optional[Literal["Not verified", "Unavailable"]] = None
    next_step: Optional[str] = None

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class IndustryReviewDimension(BaseModel):
    """Schema for industry review dimension."""
    model_config = ConfigDict(from_attributes=True)
    id: Optional[str] = None
    topic: Optional[str] = None
    finding: Optional[str] = None
    evidence: Optional[Literal["Unverified", "Needs confirmation"]] = None
    next_step: Optional[str] = None

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class GlobalMarketTrend(BaseModel):
    """Schema for global market trend."""
    model_config = ConfigDict(from_attributes=True)
    id: Optional[str] = None
    scope: Optional[Literal["Global", "Operating regions"]] = None
    topic: Optional[str] = None
    finding: Optional[str] = None
    evidence: Optional[Literal["Unverified", "Unavailable"]] = None
    next_step: Optional[str] = None

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class InferredRequirement(BaseModel):
    """Schema for inferred requirement."""
    model_config = ConfigDict(from_attributes=True)
    id: Optional[str] = None
    topic: Optional[str] = None
    basis: Optional[str] = None
    status: Optional[Literal["Unverified"]] = None
    next_step: Optional[str] = None

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class BusinessChallenge(BaseModel):
    """Schema for business challenge."""
    model_config = ConfigDict(from_attributes=True)
    id: Optional[str] = None
    topic: Optional[str] = None
    basis: Optional[str] = None
    status: Optional[Literal["Unverified"]] = None
    next_step: Optional[str] = None

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class SolutionAssessment(BaseModel):
    """Schema for solution assessment."""
    model_config = ConfigDict(from_attributes=True)
    id: Optional[str] = None
    option_type: Optional[str] = None
    recommendation: Optional[str] = None
    suitability: Optional[str] = None
    limitations: Optional[str] = None
    assumptions: Optional[str] = None
    advantages: Optional[Literal["Needs review"]] = None
    evidence: Optional[Literal["Not verified"]] = None

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class CompetitorReviewDimension(BaseModel):
    """Schema for competitor review dimension."""
    model_config = ConfigDict(from_attributes=True)
    id: Optional[str] = None
    comparison_area: Optional[str] = None
    finding: Optional[str] = None
    status: Optional[Literal["Unavailable", "Unverified"]] = None
    next_step: Optional[str] = None

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class FeasibilityDimension(BaseModel):
    """Schema for feasibility dimension."""
    model_config = ConfigDict(from_attributes=True)
    id: Optional[str] = None
    dimension: Optional[str] = None
    assessment: Optional[Literal["Unknown"]] = None
    assumptions: Optional[Literal["Not assessed", "No budget estimate"]] = None
    information_gap: Optional[Literal["Needs input", "Needs known constraints"]] = None

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class FeasibilityDependency(BaseModel):
    """Schema for feasibility dependency."""
    model_config = ConfigDict(from_attributes=True)
    id: Optional[str] = None
    dependency: Optional[str] = None
    finding: Optional[str] = None
    status: Optional[Literal["Needs confirmation", "Unknown"]] = None
    next_step: Optional[str] = None

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class RiskReviewItem(BaseModel):
    """Schema for risk review item."""
    model_config = ConfigDict(from_attributes=True)
    id: Optional[str] = None
    risk_area: Optional[str] = None
    finding: Optional[str] = None
    status: Optional[Literal["Unverified", "Needs confirmation", "Unknown", "Needs review"]] = None
    next_step: Optional[str] = None

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class OpportunityArea(BaseModel):
    """Schema for opportunity area."""
    model_config = ConfigDict(from_attributes=True)
    id: Optional[str] = None
    name: Optional[str] = None
    status: Optional[Literal["Needs confirmation"]] = None
    priority: Optional[Literal["Unranked"]] = None
    note: Optional[str] = None

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class FinalAssessment(BaseModel):
    """Schema for final assessment."""
    model_config = ConfigDict(from_attributes=True)
    summary: Optional[str] = None
    limitations: Optional[str] = None
    assumptions: Optional[str] = None
    unknowns: Optional[str] = None

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class Recommendation(BaseModel):
    """Schema for recommendation."""
    model_config = ConfigDict(from_attributes=True)
    id: Optional[str] = None
    recommendation: Optional[str] = None
    basis: Optional[str] = None
    status: Optional[Literal["Unverified"]] = None

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class ReportSections(BaseModel):
    """Schema for AI-generated report sections."""
    model_config = ConfigDict(from_attributes=True)
    company_profile_topics: Optional[List[CompanyProfileTopic]] = Field(default_factory=list)
    industry_review_dimensions: Optional[List[IndustryReviewDimension]] = Field(default_factory=list)
    global_market_trends: Optional[List[GlobalMarketTrend]] = Field(default_factory=list)
    inferred_requirements: Optional[List[InferredRequirement]] = Field(default_factory=list)
    business_challenges: Optional[List[BusinessChallenge]] = Field(default_factory=list)
    solution_assessments: Optional[List[SolutionAssessment]] = Field(default_factory=list)
    competitor_review_dimensions: Optional[List[CompetitorReviewDimension]] = Field(default_factory=list)
    feasibility_dimensions: Optional[List[FeasibilityDimension]] = Field(default_factory=list)
    feasibility_dependencies: Optional[List[FeasibilityDependency]] = Field(default_factory=list)
    risk_review_items: Optional[List[RiskReviewItem]] = Field(default_factory=list)
    opportunity_areas: Optional[List[OpportunityArea]] = Field(default_factory=list)
    final_assessment: Optional[FinalAssessment] = None
    recommendations: Optional[List[Recommendation]] = Field(default_factory=list)

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class ResearchReportSummary(BaseModel):
    """Schema for research report summary in list."""
    id: Optional[int] = None
    company_name: Optional[str] = None
    status: Optional[Literal["in_progress", "complete", "needs_attention"]] = None
    review_status: Optional[str] = None
    operating_regions: Optional[str] = None
    last_updated_at: Optional[datetime] = None

    model_config = {"from_attributes": True}

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class ResearchReportResponse(BaseModel):
    """Schema for full research report response."""
    id: Optional[int] = None
    company_name: Optional[str] = None
    company_website: Optional[str] = None
    industry_domain: Optional[str] = None
    operating_regions: Optional[str] = None
    contact_person: Optional[str] = None
    known_business_requirements: Optional[str] = None
    research_instructions: Optional[str] = None
    research_depth: Optional[str] = None
    status: Optional[Literal["in_progress", "complete", "needs_attention"]] = None
    review_status: Optional[str] = None
    source_status: Optional[str] = None
    report_sections: Optional[ReportSections] = None
    conflicts_detected: Optional[List[ConflictItem]] = Field(default_factory=list)
    created_by_email: Optional[str] = None
    created_at: Optional[datetime] = None
    last_updated_at: Optional[datetime] = None

    model_config = {"from_attributes": True}

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class ResearchReportListResponse(BaseModel):
    """Schema for list of research reports."""
    model_config = ConfigDict(from_attributes=True)
    items: Optional[List[ResearchReportSummary]] = None
    total: Optional[int] = None

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class ReportStats(BaseModel):
    """Schema for report counts by status."""
    model_config = ConfigDict(from_attributes=True)
    drafts: Optional[int] = None
    in_progress: Optional[int] = None
    complete: Optional[int] = None
    needs_attention: Optional[int] = None

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class ErrorDetail(BaseModel):
    """Schema for individual error detail."""
    model_config = ConfigDict(from_attributes=True)
    field: str
    message: str


class Error(BaseModel):
    """Schema for error response."""
    model_config = ConfigDict(from_attributes=True)
    detail: str
    errors: List[ErrorDetail] = Field(default_factory=list)
