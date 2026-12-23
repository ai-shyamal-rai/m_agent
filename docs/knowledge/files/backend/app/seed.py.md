---
type: Source File
title: backend/app/seed.py
description: 'Seed data: `seed_data`, `_seed_drafts`, `_seed_reports`, `_seed_activity_events` and 2 more.'
resource: backend/app/seed.py
tags:
- python
- seed-data
role: Seed data
language: python
lines: 451
symbols: 6
source_sha256: c3b758ea18e8403fbe13c0a9b290fdf39ca0a6758fc51643dee2c793e738f175
generated:
  by: agentic-sdlc/knowledge-1
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Seed data: `seed_data`, `_seed_drafts`, `_seed_reports`, `_seed_activity_events` and 2 more.

# Functions and classes

### `seed_data` — function · line 25

```
def seed_data(db: Session) -> None
```

Seed demo data for the application.

### `_seed_drafts` — function · line 40

```
def _seed_drafts(db: Session) -> None
```

Seed prospect drafts.

### `_seed_reports` — function · line 89

```
def _seed_reports(db: Session) -> None
```

Seed research reports.

### `_seed_activity_events` — function · line 152

```
def _seed_activity_events(db: Session) -> None
```

Seed activity events for existing drafts and reports.

### `_get_complete_report_sections` — function · line 194

```
def _get_complete_report_sections() -> dict
```

Return sample report sections for a complete report.

### `_get_needs_attention_sections` — function · line 418

```
def _get_needs_attention_sections() -> dict
```

Return sample report sections for a needs_attention report.

# Dependencies

Project files this file uses:

- [backend/app/models/__init__.py](/files/backend/app/models/__init__.py.md)

Libraries: `logging`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
