---
type: Source File
title: backend/app/schemas/activity_event.py
description: Defines the response schema for activity events associated with drafts or reports.
resource: backend/app/schemas/activity_event.py
tags:
- python
- request-response-schemas
role: Request/response schemas
language: python
lines: 73
symbols: 3
source_sha256: 1eef231661077bfbd97855f61df7ea72f069cff27272cf820cf22069e6bd615f
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Defines the response schema for activity events associated with drafts or reports.

# Functions and classes

### `_agentic_lenient_value` — function · line 11

```
def _agentic_lenient_value(cls, name, value)
```

Takes a schema class, field name, and value and converts compatible database values to the declared field type before validation, including numeric, date, and JSON-string values.

### `ActivityEventResponse` — class · line 58

```
class ActivityEventResponse(BaseModel)
```

Defines an activity-event response with its id, draft_id, report_id, title, text, and created_at fields.

#### `ActivityEventResponse._agentic_lenient` — method · line 71

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and validation information and applies _agentic_lenient_value before ActivityEventResponse validates the field.

# Dependencies

Libraries: `datetime`, `typing`, `pydantic`

# Related

- [Architecture overview](/architecture.md)
