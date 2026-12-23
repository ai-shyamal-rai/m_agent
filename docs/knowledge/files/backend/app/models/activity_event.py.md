---
type: Source File
title: backend/app/models/activity_event.py
description: Defines the SQLAlchemy model for activity timeline entries associated with prospect drafts and research reports.
resource: backend/app/models/activity_event.py
tags:
- python
- database-models
role: Database models
language: python
lines: 33
symbols: 1
source_sha256: 9aca5cac06a3005bc926341dd722b4071b03f380be833df9f70c90c681403922
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Defines the SQLAlchemy model for activity timeline entries associated with prospect drafts and research reports.

# Functions and classes

### `ActivityEvent` — class · line 23

```
class ActivityEvent(Base)
```

Defines the `researchai_activity_events` table with an ID, optional cascading `draft_id` and `report_id` foreign keys, required `title`, optional `text`, and a server-generated `created_at` timestamp.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `os`, `sys`, `sqlalchemy`, `sqlalchemy.sql`

# Related

- [Architecture overview](/architecture.md)
