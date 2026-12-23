---
type: Source File
title: backend/tests/test_models.py
description: Tests the database model defaults, field storage, status updates, and activity-event relationships.
resource: backend/tests/test_models.py
tags:
- python
- database-models
role: Database models
language: python
lines: 218
symbols: 16
source_sha256: 37d1f9fbe8367edc767c0fd807755ed0bfea8a9249ed994851ff8b8e6fceb201
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Tests the database model defaults, field storage, status updates, and activity-event relationships.

# Functions and classes

### `TestProspectDraft` — class · line 7

```
class TestProspectDraft
```

Groups database-session tests for creating `ProspectDraft` records and checking their fields and defaults.

#### `TestProspectDraft.test_creates_draft_with_required_fields` — method · line 10

```
def test_creates_draft_with_required_fields(self, db_session)
```

Uses `db_session` to save a `ProspectDraft` with `company_name` and verifies its ID, default status, default research depth, and empty conflicts list.

#### `TestProspectDraft.test_creates_draft_with_all_fields` — method · line 24

```
def test_creates_draft_with_all_fields(self, db_session)
```

Uses `db_session` to save a `ProspectDraft` with all intake fields and verifies the stored field values.

#### `TestProspectDraft.test_conflicts_detected_defaults_to_empty_list` — method · line 48

```
def test_conflicts_detected_defaults_to_empty_list(self, db_session)
```

Uses `db_session` to save a `ProspectDraft` without `conflicts_detected` and verifies that it defaults to an empty list.

#### `TestProspectDraft.test_conflicts_detected_can_store_objects` — method · line 56

```
def test_conflicts_detected_can_store_objects(self, db_session)
```

Uses `db_session` to save conflict objects in `ProspectDraft.conflicts_detected` and verifies they are retained.

### `TestResearchReport` — class · line 71

```
class TestResearchReport
```

Groups database-session tests for creating `ResearchReport` records and checking their fields and defaults.

#### `TestResearchReport.test_creates_report_with_required_fields` — method · line 74

```
def test_creates_report_with_required_fields(self, db_session)
```

Uses `db_session` to save a `ResearchReport` with `company_name` and verifies its ID, default status, review status, and source status.

#### `TestResearchReport.test_creates_report_with_all_fields` — method · line 88

```
def test_creates_report_with_all_fields(self, db_session)
```

Uses `db_session` to save a `ResearchReport` with report details and sections and verifies selected stored values.

#### `TestResearchReport.test_report_sections_defaults_to_empty_dict` — method · line 118

```
def test_report_sections_defaults_to_empty_dict(self, db_session)
```

Uses `db_session` to save a `ResearchReport` without `report_sections` and verifies that it defaults to an empty dictionary.

#### `TestResearchReport.test_status_can_be_updated` — method · line 126

```
def test_status_can_be_updated(self, db_session)
```

Uses `db_session` to change a saved `ResearchReport` status to `complete` and verifies the updated value.

### `TestActivityEvent` — class · line 138

```
class TestActivityEvent
```

Groups database-session tests for activity-event creation, relationships, and required or optional fields.

#### `TestActivityEvent.test_creates_event_for_draft` — method · line 141

```
def test_creates_event_for_draft(self, db_session)
```

Uses `db_session` to save an `ActivityEvent` linked to a `ProspectDraft` and verifies its ID, draft link, missing report link, and title.

#### `TestActivityEvent.test_creates_event_for_report` — method · line 160

```
def test_creates_event_for_report(self, db_session)
```

Uses `db_session` to save an `ActivityEvent` linked to a `ResearchReport` and verifies the event’s report relationship.

#### `TestActivityEvent.test_event_can_link_both_draft_and_report` — method · line 179

```
def test_event_can_link_both_draft_and_report(self, db_session)
```

Uses `db_session` to save an `ActivityEvent` with both draft and report links and verifies that both links are stored.

#### `TestActivityEvent.test_title_is_required` — method · line 198

```
def test_title_is_required(self, db_session)
```

Uses `db_session` to verify that an `ActivityEvent` cannot be saved without its required title.

#### `TestActivityEvent.test_text_is_optional` — method · line 208

```
def test_text_is_optional(self, db_session)
```

Uses `db_session` to save an `ActivityEvent` without text and verifies that the optional text field may be empty.

# Dependencies

Project files this file uses:

- [backend/app/models/__init__.py](/files/backend/app/models/__init__.py.md)

Libraries: `pytest`, `datetime`

# Related

- [Architecture overview](/architecture.md)
