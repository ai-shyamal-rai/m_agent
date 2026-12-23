---
type: Source File
title: backend/app/models/research_report.py
description: Defines the SQLAlchemy model and database table for research reports, including prospect details, report sections, status fields, and timestamps.
resource: backend/app/models/research_report.py
tags:
- python
- database-models
role: Database models
language: python
lines: 44
symbols: 1
source_sha256: 384a34df0ea88fdfd1126011dc3c7cc3a2efe3734a22caf1675ba4d44d48bca5
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Defines the SQLAlchemy model and database table for research reports, including prospect details, report sections, status fields, and timestamps.

# Functions and classes

### `ResearchReport` — class · line 23

```
class ResearchReport(Base)
```

ResearchReport maps the research report fields to the researchai_research_reports database table.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `os`, `sys`, `sqlalchemy`, `sqlalchemy.sql`

# Related

- [Architecture overview](/architecture.md)
