---
type: Source File
title: backend/app/routers/research_reports.py
description: Defines API routes for listing, creating, reading, updating, deleting, and managing research reports and their activity.
resource: backend/app/routers/research_reports.py
tags:
- python
- api-routes
role: API routes
language: python
lines: 393
symbols: 10
source_sha256: 235ba43442394b4ee723785d1ce9608ddd2d2a84a2a5d80171d0dccfc6ac2c93
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Defines API routes for listing, creating, reading, updating, deleting, and managing research reports and their activity.

# Functions and classes

### `list_research_reports` — API endpoint · line 42

```
def list_research_reports(status: str | None=Query(None, pattern='^(in_progress|complete|needs_attention)?$'), q: str | None=Query(None, max_length=200), db: Session=Depends(get_db))
```

Accepts optional `status` and `q` filters and returns matching research reports with a total count from `GET /research-reports`.

### `get_report_stats` — API endpoint · line 72

```
def get_report_stats(db: Session=Depends(get_db))
```

Counts prospect drafts and research reports by status and returns those counts from `GET /research-reports/stats`.

### `create_research_report` — API endpoint · line 97

```
def create_research_report(report_data: ReportCreate, db: Session=Depends(get_db))
```

Accepts `ReportCreate`, creates an in-progress research report and its activity event, and returns the report from `POST /research-reports`.

### `get_research_report` — API endpoint · line 140

```
def get_research_report(report_id: int, db: Session=Depends(get_db))
```

Accepts a `report_id` and returns the matching report from `GET /research-reports/{report_id}`, or a 404 response if it is absent.

### `update_research_report` — API endpoint · line 156

```
def update_research_report(report_id: int, report_data: ReportUpdate, db: Session=Depends(get_db))
```

Accepts a `report_id` and `ReportUpdate`, updates the matching report, and returns it from `PUT /research-reports/{report_id}`, or a 404 response if it is absent.

### `delete_research_report` — API endpoint · line 205

```
def delete_research_report(report_id: int, db: Session=Depends(get_db))
```

Accepts a `report_id` and deletes the matching research report through `DELETE /research-reports/{report_id}`.

### `regenerate_report` — API endpoint · line 232

```
def regenerate_report(report_id: int, db: Session=Depends(get_db))
```

Accepts a `report_id`, uses the report-generation service to regenerate report content, and returns the route’s report result.

### `update_review_status` — API endpoint · line 275

```
def update_review_status(report_id: int, review_status_data: dict[str, str], db: Session=Depends(get_db))
```

Accepts a `report_id` and review-status input, updates the matching report’s review status, and returns the route’s result.

### `get_report_activity` — API endpoint · line 331

```
def get_report_activity(report_id: int, db: Session=Depends(get_db))
```

Accepts a `report_id` and returns its activity events from the report activity route.

### `_detect_conflicts` — function · line 354

```
def _detect_conflicts(data: dict[str, Any]) -> list[dict[str, str]]
```

Accepts report data and returns conflict descriptions detected for that data.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/models/__init__.py](/files/backend/app/models/__init__.py.md)
- [backend/app/schemas/__init__.py](/files/backend/app/schemas/__init__.py.md)
- [backend/app/services/ai_service.py](/files/backend/app/services/ai_service.py.md)

Libraries: `logging`, `typing`, `fastapi`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
