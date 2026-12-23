---
type: Source File
title: backend/app/schemas/prospect_draft.py
description: Defines request and response schemas for creating and returning prospect drafts.
resource: backend/app/schemas/prospect_draft.py
tags:
- python
- request-response-schemas
role: Request/response schemas
language: python
lines: 126
symbols: 9
source_sha256: 284753a201d7d7e5bb101c44543d04660c84deb5edf0502e92e23d6dbecec857
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Defines request and response schemas for creating and returning prospect drafts.

# Functions and classes

### `_agentic_lenient_value` — function · line 12

```
def _agentic_lenient_value(cls, name, value)
```

Takes a schema class, field name, and value and converts compatible database values to the declared field type before validation, including numeric, date, and JSON-string values.

### `ConflictItem` — class · line 59

```
class ConflictItem(BaseModel)
```

Defines a schema for an optional conflict field and message and supports construction from object attributes.

#### `ConflictItem._agentic_lenient` — method · line 67

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and validation information and applies _agentic_lenient_value before ConflictItem validates the field.

### `ProspectDraftCreate` — class · line 71

```
class ProspectDraftCreate(BaseModel)
```

Defines prospect-draft input fields, including company details and research_depth, and requires company_name or company_website.

#### `ProspectDraftCreate.validate_company_identifier` — method · line 84

```
def validate_company_identifier(self)
```

Takes the validated ProspectDraftCreate instance, rejects it if both company_name and company_website are absent, and otherwise returns the instance.

### `ProspectDraftResponse` — class · line 91

```
class ProspectDraftResponse(BaseModel)
```

Defines the response fields for a prospect draft, including its id, company details, status, conflicts_detected, creator email, and timestamps.

#### `ProspectDraftResponse._agentic_lenient` — method · line 112

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and validation information and applies _agentic_lenient_value before ProspectDraftResponse validates the field.

### `ProspectDraftListResponse` — class · line 116

```
class ProspectDraftListResponse(BaseModel)
```

Defines a response containing prospect-draft items and a total count.

#### `ProspectDraftListResponse._agentic_lenient` — method · line 124

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and validation information and applies _agentic_lenient_value before ProspectDraftListResponse validates the field.

# Dependencies

Libraries: `pydantic`, `datetime`, `typing`

# Related

- [Architecture overview](/architecture.md)
