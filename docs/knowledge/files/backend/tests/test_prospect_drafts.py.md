---
type: Source File
title: backend/tests/test_prospect_drafts.py
description: 'Tests: `TestListProspectDrafts`, `TestCreateProspectDraft`, `TestGetProspectDraft`, `TestUpdateProspectDraft` and 3 more.'
resource: backend/tests/test_prospect_drafts.py
tags:
- python
- tests
role: Tests
language: python
lines: 338
symbols: 28
source_sha256: c619116ba0cf145c5b154f6074087306ef751151d200c4ae24e46239218a5306
generated:
  by: agentic-sdlc/knowledge-1
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Tests: `TestListProspectDrafts`, `TestCreateProspectDraft`, `TestGetProspectDraft`, `TestUpdateProspectDraft` and 3 more.

# Functions and classes

### `TestListProspectDrafts` — class · line 12

```
class TestListProspectDrafts
```

Tests for GET /api/prospect-drafts endpoint.

#### `TestListProspectDrafts.test_returns_empty_list_when_no_drafts` — method · line 15

```
def test_returns_empty_list_when_no_drafts(self, db_session)
```

Test that empty list is returned when no drafts exist.

#### `TestListProspectDrafts.test_returns_list_of_drafts` — method · line 24

```
def test_returns_list_of_drafts(self, db_session)
```

Test that drafts are returned in list.

#### `TestListProspectDrafts.test_filters_by_status` — method · line 41

```
def test_filters_by_status(self, db_session)
```

Test that drafts can be filtered by status.

### `TestCreateProspectDraft` — class · line 56

```
class TestCreateProspectDraft
```

Tests for POST /api/prospect-drafts endpoint.

#### `TestCreateProspectDraft.test_creates_draft_with_company_name` — method · line 59

```
def test_creates_draft_with_company_name(self, db_session)
```

Test that draft is created with company_name.

#### `TestCreateProspectDraft.test_creates_draft_with_company_website` — method · line 77

```
def test_creates_draft_with_company_website(self, db_session)
```

Test that draft is created with company_website only.

#### `TestCreateProspectDraft.test_rejects_draft_without_company_identifier` — method · line 91

```
def test_rejects_draft_without_company_identifier(self, db_session)
```

Test that 422 is returned when neither company_name nor company_website provided.

#### `TestCreateProspectDraft.test_creates_draft_with_all_fields` — method · line 102

```
def test_creates_draft_with_all_fields(self, db_session)
```

Test that draft is created with all fields.

#### `TestCreateProspectDraft.test_logs_activity_event_on_create` — method · line 129

```
def test_logs_activity_event_on_create(self, db_session)
```

Test that activity event is logged when draft is created.

### `TestGetProspectDraft` — class · line 147

```
class TestGetProspectDraft
```

Tests for GET /api/prospect-drafts/{draft_id} endpoint.

#### `TestGetProspectDraft.test_returns_draft_by_id` — method · line 150

```
def test_returns_draft_by_id(self, db_session)
```

Test that draft is returned by ID.

#### `TestGetProspectDraft.test_returns_404_for_nonexistent_draft` — method · line 163

```
def test_returns_404_for_nonexistent_draft(self, db_session)
```

Test that 404 is returned for nonexistent draft ID.

### `TestUpdateProspectDraft` — class · line 171

```
class TestUpdateProspectDraft
```

Tests for PUT /api/prospect-drafts/{draft_id} endpoint.

#### `TestUpdateProspectDraft.test_updates_draft_fields` — method · line 174

```
def test_updates_draft_fields(self, db_session)
```

Test that draft fields are updated.

#### `TestUpdateProspectDraft.test_returns_404_for_nonexistent_draft` — method · line 193

```
def test_returns_404_for_nonexistent_draft(self, db_session)
```

Test that 404 is returned for nonexistent draft ID.

#### `TestUpdateProspectDraft.test_rejects_update_without_company_identifier` — method · line 202

```
def test_rejects_update_without_company_identifier(self, db_session)
```

Test that 422 is returned when neither company_name nor company_website provided.

### `TestDeleteProspectDraft` — class · line 216

```
class TestDeleteProspectDraft
```

Tests for DELETE /api/prospect-drafts/{draft_id} endpoint.

#### `TestDeleteProspectDraft.test_deletes_draft` — method · line 219

```
def test_deletes_draft(self, db_session)
```

Test that draft is deleted.

#### `TestDeleteProspectDraft.test_returns_404_for_nonexistent_draft` — method · line 234

```
def test_returns_404_for_nonexistent_draft(self, db_session)
```

Test that 404 is returned for nonexistent draft ID.

### `TestGetDraftActivity` — class · line 241

```
class TestGetDraftActivity
```

Tests for GET /api/prospect-drafts/{draft_id}/activity endpoint.

#### `TestGetDraftActivity.test_returns_activity_events` — method · line 244

```
def test_returns_activity_events(self, db_session)
```

Test that activity events are returned for a draft.

#### `TestGetDraftActivity.test_returns_empty_list_when_no_events` — method · line 264

```
def test_returns_empty_list_when_no_events(self, db_session)
```

Test that empty list is returned when no events exist.

#### `TestGetDraftActivity.test_returns_404_for_nonexistent_draft` — method · line 275

```
def test_returns_404_for_nonexistent_draft(self, db_session)
```

Test that 404 is returned for nonexistent draft ID.

### `TestGenerateReportFromDraft` — class · line 282

```
class TestGenerateReportFromDraft
```

Tests for POST /api/prospect-drafts/{draft_id}/generate endpoint.

#### `TestGenerateReportFromDraft.test_generates_report_successfully` — method · line 285

```
def test_generates_report_successfully(self, db_session)
```

Test that report is generated from draft.

#### `TestGenerateReportFromDraft.test_returns_404_for_nonexistent_draft` — method · line 313

```
def test_returns_404_for_nonexistent_draft(self, db_session)
```

Test that 404 is returned for nonexistent draft ID.

#### `TestGenerateReportFromDraft.test_returns_503_when_ai_unavailable` — method · line 323

```
def test_returns_503_when_ai_unavailable(self, db_session)
```

Test that 503 is returned when AI service is unavailable.

# Dependencies

Project files this file uses:

- [backend/app/main.py](/files/backend/app/main.py.md)
- [backend/app/models/__init__.py](/files/backend/app/models/__init__.py.md)

Libraries: `pytest`, `fastapi.testclient`, `unittest.mock`

# Related

- [Architecture overview](/architecture.md)
