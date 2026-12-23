---
type: Source File
title: backend/tests/test_research_reports.py
description: 'Tests: `TestListResearchReports`, `TestGetReportStats`, `TestCreateResearchReport`, `TestGetResearchReport` and 5 more.'
resource: backend/tests/test_research_reports.py
tags:
- python
- tests
role: Tests
language: python
lines: 396
symbols: 35
source_sha256: b035d96891fe2d1e3b5df3ed69efe51afff76b07c38850f51ec3f8dbbdf015bc
generated:
  by: agentic-sdlc/knowledge-1
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Tests: `TestListResearchReports`, `TestGetReportStats`, `TestCreateResearchReport`, `TestGetResearchReport` and 5 more.

# Functions and classes

### `TestListResearchReports` — class · line 12

```
class TestListResearchReports
```

Tests for GET /api/research-reports endpoint.

#### `TestListResearchReports.test_returns_empty_list_when_no_reports` — method · line 15

```
def test_returns_empty_list_when_no_reports(self, db_session)
```

Test that empty list is returned when no reports exist.

#### `TestListResearchReports.test_returns_list_of_reports` — method · line 24

```
def test_returns_list_of_reports(self, db_session)
```

Test that reports are returned in list.

#### `TestListResearchReports.test_filters_by_status` — method · line 38

```
def test_filters_by_status(self, db_session)
```

Test that reports can be filtered by status.

#### `TestListResearchReports.test_searches_by_company_name` — method · line 52

```
def test_searches_by_company_name(self, db_session)
```

Test that reports can be searched by company_name.

#### `TestListResearchReports.test_searches_by_operating_regions` — method · line 66

```
def test_searches_by_operating_regions(self, db_session)
```

Test that reports can be searched by operating_regions.

### `TestGetReportStats` — class · line 81

```
class TestGetReportStats
```

Tests for GET /api/research-reports/stats endpoint.

#### `TestGetReportStats.test_returns_zero_counts_when_empty` — method · line 84

```
def test_returns_zero_counts_when_empty(self, db_session)
```

Test that zero counts are returned when no reports exist.

#### `TestGetReportStats.test_returns_correct_counts` — method · line 95

```
def test_returns_correct_counts(self, db_session)
```

Test that correct counts are returned for reports and drafts.

### `TestCreateResearchReport` — class · line 116

```
class TestCreateResearchReport
```

Tests for POST /api/research-reports endpoint.

#### `TestCreateResearchReport.test_creates_report_with_required_fields` — method · line 119

```
def test_creates_report_with_required_fields(self, db_session)
```

Test that report is created with required company_name.

#### `TestCreateResearchReport.test_creates_report_with_all_fields` — method · line 134

```
def test_creates_report_with_all_fields(self, db_session)
```

Test that report is created with all fields.

#### `TestCreateResearchReport.test_requires_company_name` — method · line 156

```
def test_requires_company_name(self, db_session)
```

Test that company_name is required.

### `TestGetResearchReport` — class · line 168

```
class TestGetResearchReport
```

Tests for GET /api/research-reports/{report_id} endpoint.

#### `TestGetResearchReport.test_returns_report_by_id` — method · line 171

```
def test_returns_report_by_id(self, db_session)
```

Test that report is returned by ID.

#### `TestGetResearchReport.test_returns_404_for_nonexistent_report` — method · line 184

```
def test_returns_404_for_nonexistent_report(self, db_session)
```

Test that 404 is returned for nonexistent report ID.

#### `TestGetResearchReport.test_returns_report_with_sections` — method · line 190

```
def test_returns_report_with_sections(self, db_session)
```

Test that report includes report_sections.

### `TestUpdateResearchReport` — class · line 209

```
class TestUpdateResearchReport
```

Tests for PUT /api/research-reports/{report_id} endpoint.

#### `TestUpdateResearchReport.test_updates_report_fields` — method · line 212

```
def test_updates_report_fields(self, db_session)
```

Test that report fields are updated.

#### `TestUpdateResearchReport.test_returns_404_for_nonexistent_report` — method · line 231

```
def test_returns_404_for_nonexistent_report(self, db_session)
```

Test that 404 is returned for nonexistent report ID.

### `TestDeleteResearchReport` — class · line 241

```
class TestDeleteResearchReport
```

Tests for DELETE /api/research-reports/{report_id} endpoint.

#### `TestDeleteResearchReport.test_deletes_report` — method · line 244

```
def test_deletes_report(self, db_session)
```

Test that report is deleted.

#### `TestDeleteResearchReport.test_returns_404_for_nonexistent_report` — method · line 259

```
def test_returns_404_for_nonexistent_report(self, db_session)
```

Test that 404 is returned for nonexistent report ID.

### `TestRegenerateReport` — class · line 266

```
class TestRegenerateReport
```

Tests for POST /api/research-reports/{report_id}/generate endpoint.

#### `TestRegenerateReport.test_regenerates_report_sections` — method · line 269

```
def test_regenerates_report_sections(self, db_session)
```

Test that report sections are regenerated.

#### `TestRegenerateReport.test_returns_404_for_nonexistent_report` — method · line 292

```
def test_returns_404_for_nonexistent_report(self, db_session)
```

Test that 404 is returned for nonexistent report ID.

#### `TestRegenerateReport.test_returns_503_when_ai_unavailable` — method · line 302

```
def test_returns_503_when_ai_unavailable(self, db_session)
```

Test that 503 is returned when AI service is unavailable.

### `TestUpdateReviewStatus` — class · line 319

```
class TestUpdateReviewStatus
```

Tests for PATCH /api/research-reports/{report_id}/review-status endpoint.

#### `TestUpdateReviewStatus.test_updates_review_status` — method · line 322

```
def test_updates_review_status(self, db_session)
```

Test that review status is updated.

#### `TestUpdateReviewStatus.test_rejects_invalid_review_status` — method · line 337

```
def test_rejects_invalid_review_status(self, db_session)
```

Test that invalid review_status is rejected.

#### `TestUpdateReviewStatus.test_returns_404_for_nonexistent_report` — method · line 350

```
def test_returns_404_for_nonexistent_report(self, db_session)
```

Test that 404 is returned for nonexistent report ID.

### `TestGetReportActivity` — class · line 360

```
class TestGetReportActivity
```

Tests for GET /api/research-reports/{report_id}/activity endpoint.

#### `TestGetReportActivity.test_returns_activity_events` — method · line 363

```
def test_returns_activity_events(self, db_session)
```

Test that activity events are returned for a report.

#### `TestGetReportActivity.test_returns_empty_list_when_no_events` — method · line 380

```
def test_returns_empty_list_when_no_events(self, db_session)
```

Test that empty list is returned when no events exist.

#### `TestGetReportActivity.test_returns_404_for_nonexistent_report` — method · line 391

```
def test_returns_404_for_nonexistent_report(self, db_session)
```

Test that 404 is returned for nonexistent report ID.

# Dependencies

Project files this file uses:

- [backend/app/main.py](/files/backend/app/main.py.md)
- [backend/app/models/__init__.py](/files/backend/app/models/__init__.py.md)

Libraries: `pytest`, `fastapi.testclient`, `unittest.mock`

# Related

- [Architecture overview](/architecture.md)
