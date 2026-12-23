---
type: Source File
title: backend/app/routers/prospect_drafts.py
description: Defines API routes for creating, listing, updating, deleting, and converting prospect drafts, including their activity.
resource: backend/app/routers/prospect_drafts.py
tags:
- python
- api-routes
role: API routes
language: python
lines: 342
symbols: 8
source_sha256: 6ede47e9701c39e8a69acbcf0dec3a76f9d165c05d3cd2db1b84d38dfb7a4fd1
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Defines API routes for creating, listing, updating, deleting, and converting prospect drafts, including their activity.

# Functions and classes

### `list_prospect_drafts` — API endpoint · line 40

```
def list_prospect_drafts(status: str | None=None, db: Session=Depends(get_db))
```

Accepts an optional `status` filter and returns matching prospect drafts with a total count from `GET /prospect-drafts`.

### `create_prospect_draft` — API endpoint · line 64

```
def create_prospect_draft(draft_data: ProspectDraftCreate, db: Session=Depends(get_db))
```

Accepts `ProspectDraftCreate`, validates that `company_name` or `company_website` is present, creates a draft and activity event, and returns the draft from `POST /prospect-drafts`.

### `get_prospect_draft` — API endpoint · line 111

```
def get_prospect_draft(draft_id: int, db: Session=Depends(get_db))
```

Accepts a `draft_id` and returns the matching prospect draft from `GET /prospect-drafts/{draft_id}`, or a 404 response if it is absent.

### `update_prospect_draft` — API endpoint · line 127

```
def update_prospect_draft(draft_id: int, draft_data: ProspectDraftCreate, db: Session=Depends(get_db))
```

Accepts a `draft_id` and `ProspectDraftCreate`, validates the company identifier, updates the draft and records an activity event, then returns it from `PUT /prospect-drafts/{draft_id}`.

### `delete_prospect_draft` — API endpoint · line 176

```
def delete_prospect_draft(draft_id: int, db: Session=Depends(get_db))
```

Accepts a `draft_id` and deletes the matching prospect draft through `DELETE /prospect-drafts/{draft_id}`.

### `get_draft_activity` — API endpoint · line 206

```
def get_draft_activity(draft_id: int, db: Session=Depends(get_db))
```

Accepts a `draft_id` and returns its activity events from the draft activity route.

### `generate_report_from_draft` — API endpoint · line 234

```
def generate_report_from_draft(draft_id: int, db: Session=Depends(get_db))
```

Accepts a `draft_id`, generates a research report from the matching prospect draft, and returns the route’s report result.

### `_detect_conflicts` — function · line 303

```
def _detect_conflicts(data: dict[str, Any]) -> list[dict[str, str]]
```

Accepts prospect-draft data and returns conflict descriptions detected for that data.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/models/__init__.py](/files/backend/app/models/__init__.py.md)
- [backend/app/schemas/__init__.py](/files/backend/app/schemas/__init__.py.md)
- [backend/app/services/ai_service.py](/files/backend/app/services/ai_service.py.md)

Libraries: `logging`, `typing`, `fastapi`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
