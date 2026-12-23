---
type: Source File
title: backend/app/models/prospect_draft.py
description: Defines the SQLAlchemy model that stores prospect intake drafts and their research details.
resource: backend/app/models/prospect_draft.py
tags:
- python
- database-models
role: Database models
language: python
lines: 41
symbols: 1
source_sha256: 2f89d6ccd6282f7bb99a8f0d386add4ebe2f0856dfe516c5451c04d5a38956a5
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Defines the SQLAlchemy model that stores prospect intake drafts and their research details.

# Functions and classes

### `ProspectDraft` — class · line 23

```
class ProspectDraft(Base)
```

Defines the `researchai_prospect_drafts` table with an ID, optional company and research fields, default `research_depth` and `status`, JSON `conflicts_detected`, optional creator email, and creation and update timestamps.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `os`, `sys`, `sqlalchemy`, `sqlalchemy.sql`

# Related

- [Architecture overview](/architecture.md)
