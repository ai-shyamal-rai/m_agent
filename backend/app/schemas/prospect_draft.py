from pydantic import ConfigDict
from datetime import datetime
from typing import Optional, List, Literal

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
    field: Optional[str] = None
    message: Optional[str] = None

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class ProspectDraftCreate(BaseModel):
    """Schema for creating a prospect draft."""
    model_config = ConfigDict(from_attributes=True)
    company_name: Optional[str] = Field(None, max_length=255)
    company_website: Optional[str] = Field(None, max_length=500)
    industry_domain: Optional[str] = Field(None, max_length=255)
    operating_regions: Optional[str] = None
    contact_person: Optional[str] = Field(None, max_length=255)
    known_business_requirements: Optional[str] = None
    research_instructions: Optional[str] = None
    research_depth: Literal["standard", "detailed"] = Field(default="standard")

    @model_validator(mode="after")
    def validate_company_identifier(self):
        """Ensure at least company_name or company_website is provided."""
        if not self.company_name and not self.company_website:
            raise ValueError("Either company_name or company_website must be provided")
        return self


class ProspectDraftResponse(BaseModel):
    """Schema for prospect draft response."""
    id: Optional[int] = None
    company_name: Optional[str] = None
    company_website: Optional[str] = None
    industry_domain: Optional[str] = None
    operating_regions: Optional[str] = None
    contact_person: Optional[str] = None
    known_business_requirements: Optional[str] = None
    research_instructions: Optional[str] = None
    research_depth: Optional[str] = None
    status: Optional[str] = None
    conflicts_detected: Optional[List[ConflictItem]] = Field(default_factory=list)
    created_by_email: Optional[str] = None
    created_at: Optional[datetime] = None
    last_updated_at: Optional[datetime] = None

    model_config = {"from_attributes": True}

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class ProspectDraftListResponse(BaseModel):
    """Schema for list of prospect drafts."""
    model_config = ConfigDict(from_attributes=True)
    items: Optional[List[ProspectDraftResponse]] = None
    total: Optional[int] = None

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)
