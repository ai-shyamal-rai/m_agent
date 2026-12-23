# backend/tests/

* [__init__.py](/files/backend/tests/__init__.py.md) - Package init.
* [conftest.py](/files/backend/tests/conftest.py.md) - Backend test setup, written by the pipeline (AGENTIC_SDLC_TEST_HARNESS).
* [test_ai_service.py](/files/backend/tests/test_ai_service.py.md) - Tests: `TestGenerateReportSections`, `TestParseJsonResponse`, `TestGetEmptySections`.
* [test_models.py](/files/backend/tests/test_models.py.md) - Tests the database model defaults, field storage, status updates, and activity-event relationships.
* [test_prospect_drafts.py](/files/backend/tests/test_prospect_drafts.py.md) - Tests: `TestListProspectDrafts`, `TestCreateProspectDraft`, `TestGetProspectDraft`, `TestUpdateProspectDraft` and 3 more.
* [test_research_reports.py](/files/backend/tests/test_research_reports.py.md) - Tests: `TestListResearchReports`, `TestGetReportStats`, `TestCreateResearchReport`, `TestGetResearchReport` and 5 more.
* [test_schemas.py](/files/backend/tests/test_schemas.py.md) - Tests validation and construction of prospect-draft, research-report, and related response schemas.
* [test_zz_api_smoke.py](/files/backend/tests/test_zz_api_smoke.py.md) - API smoke tests, written by the pipeline (AGENTIC_SDLC_API_SMOKE).
