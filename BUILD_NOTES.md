# BUILD NOTES: m_agent

Shared by the backend, frontend, integration and QA agents of this build, and updated after every part, check and QA round. Read it before you write; keep to the names, routes and decisions in it.

## Rules every agent follows
- The architect's workplan and API contract are the source of truth: build the files, endpoints and screens they name, with their names. Never rename a name another file already imports.
- Import only names listed below (or from a file you write now); a missing name is a defect, not a guess.
- The frontend calls only routes the backend serves (listed below); the backend serves every route the contract names.
- Sign-in is the platform's module when the app has one (login and sign-up screens, /api/auth/*, the token on every /api call): never write or change it; for the signed-in person use current_user / @PlatformUser() / useAuth() / currentUser().

## Open problems (fix these; do not break what works)
- [integration] frontend/src/services/api.js calls GET /prospect-drafts/{}/generate, which no backend route serves (the path exists with another method).
- [integration] frontend/src/services/api.js calls GET /research-reports/{}/generate, which no backend route serves (the path exists with another method).
- [integration] frontend/src/services/api.js calls GET /research-reports/{}/review-status, which no backend route serves (the path exists with another method).

## Decisions and hand-over notes from the agents
- [Backend Developer, part 5/7] ai_service.py: Strips code fences from LLM response before JSON parsing
- [Backend Developer, part 5/7] prospect_drafts.py: All routes use db: Session = Depends(get_db) for database access
- [Backend Developer, part 5/7] prospect_drafts.py: POST /api/prospect-drafts validates company_name or company_website required before creation
- [Backend Developer, part 5/7] prospect_drafts.py: Conflict detection checks company name/website mismatch and regulated industry multi-region warnings
- [Backend Developer, part 5/7] prospect_drafts.py: Activity events logged on create, update, delete, and generate actions
- [Backend Developer, part 5/7] prospect_drafts.py: POST /api/prospect-drafts/{draft_id}/generate creates ResearchReport and copies draft fields
- [Backend Developer, part 5/7] research_reports.py: GET /api/research-reports supports status filter and q search on company_name/operating_regions
- [Backend Developer, part 5/7] research_reports.py: GET /api/research-reports/stats returns counts for drafts, in_progress, complete, needs_attention
- [Backend Developer, part 5/7] research_reports.py: PATCH /api/research-reports/{report_id}/review-status validates against enum of valid review statuses
- [Backend Developer, part 5/7] research_reports.py: POST /api/research-reports/{report_id}/generate regenerates sections and sets status to complete
- [Backend Developer, part 5/7] Next part will write seed.py and test files
- [Backend Developer, part 6/7] seed.py inserts 3 drafts, 3 reports (complete/needs_attention/in_progress), and activity events when tables are empty
- [Backend Developer, part 6/7] seed.py uses ORM only with db.add_all() - no raw SQL, no hardcoded IDs
- [Backend Developer, part 6/7] test_ai_service.py mocks Bedrock client and get_secret to test success and failure paths
- [Backend Developer, part 6/7] test_models.py uses db_session fixture from conftest to test model creation and relationships
- [Backend Developer, part 6/7] Next part will write test_prospect_drafts.py, test_research_reports.py, and test_schemas.py
- [Backend Developer, part 7/7] test_prospect_drafts.py tests all CRUD operations, activity events, and report generation from draft
- [Backend Developer, part 7/7] test_research_reports.py tests list/search/stats, CRUD, regeneration, and review status updates
- [Backend Developer, part 7/7] test_schemas.py validates all Pydantic models including Literal enums match API contract values
- [Backend Developer, part 7/7] All tests use db_session fixture from conftest.py and TestClient for API calls
- [Backend Developer, part 7/7] AI service calls are mocked in generate/regenerate tests to avoid real Bedrock calls
- [Backend developer] Backend done: 21 file(s); the frontend calls only the routes listed under 'API the backend serves'.
- [UI Developer, part 2/11] AlertCard accepts title, message or children, and a design tone such as info or warning.
- [UI Developer, part 3/11] DraftHistoryTimeline accepts a draftId prop and loads activity through api.getDraftActivity; loading, empty, error, and retry states are included.
- [UI Developer, part 3/11] EditProspectDialog accepts open, initialValues, onClose, onSave, saving, and error props; onSave receives the validated snake_case form values.
- [UI Developer, part 4/11] Layout provides the shared chosen-design shell, navigation, and Ctrl+K search using the approved report and draft list APIs; it expects routes at /, /reports, /reports/:reportId, and /drafts/:draftId.
- [UI Developer, part 5/11] ProspectForm uses props initialValues, onSaveDraft, onStartResearch, saving, error, and successMessage; successful callbacks should navigate or show feedback in the page.
- [UI Developer, part 5/11] ReportsTable accepts reports and optional onOpen, onRetry, onDelete, onSearchChange, and onStatusChange callbacks; report listing uses the ResearchReportSummary snake_case fields.
- [UI Developer, part 5/11] The backend draft-create schema requires company_name or company_website, so this form validates an identifier before saving a draft; partial drafts without either identifier cannot be saved through the published API.
- [UI Developer, part 6/11] ResearchReportTabs exposes the seven design tabs through activeTab and onTabChange props.
- [UI Developer, part 6/11] SectionTable accepts column descriptors with key, label, and optional render fields; report pages can configure each section.
- [UI Developer, part 6/11] DraftDetailsPage uses /drafts/:draftId and the existing draft API methods; report generation navigates to /reports/:id.
- [UI Developer, part 7/11] Prospect intake saves drafts via POST /api/prospect-drafts and starts reports via POST /api/research-reports; both navigate to the existing detail routes.
- [UI Developer, part 7/11] Research report sections are grouped across the approved seven tabs; section review actions use only the contract's PATCH review-status values.
- [UI Developer, part 7/11] The pages expect Layout routes /, /reports, /reports/:reportId, and /drafts/:draftId.
- [UI Developer, part 10/11] Tests use the existing ProspectProfilePage API client and MemoryRouter; no additional endpoints or routes are introduced.
- [Frontend developer] Frontend done; integration checks and QA run next.
- [QA fix round 1] Round 1 changed frontend/src/pages/ProspectProfilePage.test.jsx, frontend/src/pages/ResearchReportPage.jsx, frontend/src/pages/ResearchReportPage.test.jsx and was kept (Net improvement: resolved 2, introduced 2. Change accepted for the next verification round.).
- [QA fix round 2] Round 2 changed frontend/src/pages/ProspectProfilePage.test.jsx and was kept (Net improvement: resolved 2, introduced 2. Change accepted for the next verification round.).
- [QA fix round 3] Round 3 changed frontend/src/pages/ProspectProfilePage.test.jsx, frontend/src/pages/ResearchReportsPage.test.jsx and was kept (Net improvement: resolved 2, introduced 2. Change accepted for the next verification round.).

## API the backend serves (call these exact paths)
- GET /api/health  (backend/app/main.py)
- GET /api/prospect-drafts  (backend/app/routers/prospect_drafts.py)
- POST /api/prospect-drafts  (backend/app/routers/prospect_drafts.py)
- DELETE /api/prospect-drafts/{}  (backend/app/routers/prospect_drafts.py)
- GET /api/prospect-drafts/{}  (backend/app/routers/prospect_drafts.py)
- PUT /api/prospect-drafts/{}  (backend/app/routers/prospect_drafts.py)
- GET /api/prospect-drafts/{}/activity  (backend/app/routers/prospect_drafts.py)
- POST /api/prospect-drafts/{}/generate  (backend/app/routers/prospect_drafts.py)
- GET /api/research-reports  (backend/app/routers/research_reports.py)
- POST /api/research-reports  (backend/app/routers/research_reports.py)
- GET /api/research-reports/stats  (backend/app/routers/research_reports.py)
- DELETE /api/research-reports/{}  (backend/app/routers/research_reports.py)
- GET /api/research-reports/{}  (backend/app/routers/research_reports.py)
- PUT /api/research-reports/{}  (backend/app/routers/research_reports.py)
- GET /api/research-reports/{}/activity  (backend/app/routers/research_reports.py)
- POST /api/research-reports/{}/generate  (backend/app/routers/research_reports.py)
- PATCH /api/research-reports/{}/review-status  (backend/app/routers/research_reports.py)

## Screens (routes of the frontend)
- *, /, /drafts/:draftId, /reports, /reports/:reportId, drafts/:draftId, reports, reports/:reportId

## Written so far (62 files): what each file defines
### backend
- backend/app/__init__.py
- backend/app/agentic_db_schema.py: DB_SCHEMA
- backend/app/database.py: get_db()
- backend/app/main.py: lifespan(app); health_check(); _SPA_MEDIA_TYPES; _STATIC_DIR; _AGENTIC_MODEL_MODULES; _AGENTIC_FILL_HINTS; _AGENTIC_FILL_ROWS
- backend/app/models/__init__.py
- backend/app/models/activity_event.py: class ActivityEvent(Base) [id, draft_id, report_id, title, text, created_at]
- backend/app/models/prospect_draft.py: class ProspectDraft(Base) [id, company_name, company_website, industry_domain, operating_regions, contact_person, known_business_requirements, research_instructions, research_depth, status, conflicts_detected, created_by_email, created_at, last_updated_at]
- backend/app/models/research_report.py: class ResearchReport(Base) [id, company_name, company_website, industry_domain, operating_regions, contact_person, known_business_requirements, research_instructions, research_depth, status, review_status, source_status, report_sections, conflicts_detected]
- backend/app/routers/__init__.py
- backend/app/routers/prospect_drafts.py: router; list_prospect_drafts(status, db); create_prospect_draft(draft_data, db); get_prospect_draft(draft_id, db); update_prospect_draft(draft_id, draft_data, db); delete_prospect_draft(draft_id, db); get_draft_activity(draft_id, db); generate_report_from_draft(draft_id, db)
- backend/app/routers/research_reports.py: router; list_research_reports(status, q, db); get_report_stats(db); create_research_report(report_data, db); get_research_report(report_id, db); update_research_report(report_id, report_data, db); delete_research_report(report_id, db); regenerate_report(report_id, db); update_review_status(report_id, review_status_data, db); get_report_activity(report_id, db)
- backend/app/schemas/__init__.py
- backend/app/schemas/activity_event.py: class ActivityEventResponse(BaseModel) [id, draft_id, report_id, title, text, created_at, model_config]
- backend/app/schemas/prospect_draft.py: class ConflictItem(BaseModel) [field, message, model_config]; class ProspectDraftCreate(BaseModel) [company_name, company_website, industry_domain, operating_regions, contact_person, known_business_requirements, research_instructions, research_depth, model_config]; class ProspectDraftResponse(BaseModel) [id, company_name, company_website, industry_domain, operating_regions, contact_person, known_business_requirements, research_instructions, research_depth, status, conflicts_detected, created_by_email, created_at, last_updated_at]; class ProspectDraftListResponse(BaseModel) [items, total, model_config]
- backend/app/schemas/research_report.py: class ConflictItem(BaseModel) [field, message, model_config]; class ReportCreate(BaseModel) [company_name, company_website, industry_domain, operating_regions, contact_person, known_business_requirements, research_instructions, research_depth, model_config]; class ReportUpdate(BaseModel) [company_name, company_website, industry_domain, operating_regions, contact_person, known_business_requirements, research_instructions, model_config]; class CompanyProfileTopic(BaseModel) [id, topic, finding, evidence, next_step, model_config]; class IndustryReviewDimension(BaseModel) [id, topic, finding, evidence, next_step, model_config]; class GlobalMarketTrend(BaseModel) [id, scope, topic, finding, evidence, next_step, model_config]; class InferredRequirement(BaseModel) [id, topic, basis, status, next_step, model_config]; class BusinessChallenge(BaseModel) [id, topic, basis, status, next_step, model_config]; class SolutionAssessment(BaseModel) [id, option_type, recommendation, suitability, limitations, assumptions, advantages, evidence, model_config]; class CompetitorReviewDimension(BaseModel) [id, comparison_area, finding, status, next_step, model_config]; class FeasibilityDimension(BaseModel) [id, dimension, assessment, assumptions, information_gap, model_config]; class FeasibilityDependency(BaseModel) [id, dependency, finding, status, next_step, model_config]
- backend/app/secretsmanager.py: get_secret(key, default); get_bedrock_model_id(); get_aws_region(); get_database_url()
- backend/app/seed.py: seed_data(db)
- backend/app/services/__init__.py
- backend/app/services/ai_service.py: get_bedrock_client(); generate_report_sections(company_name, company_website, industry_domain, operating_regions, contact_person, known_business_requirements)
- backend/app/services/forecasting.py: _Z_SCORES; SUPPORTED_MODELS; _MIN_OBSERVATIONS; class ForecastError(ValueError); forecast_series(values, horizon, model, confidence, periods); detect_anomalies(values, sensitivity, periods); forecast_accuracy_metrics(actual, predicted)
- backend/secretsmanager.py: get_secret(key, default); get_bedrock_model_id(); get_aws_region(); get_database_url()
- backend/tests/__init__.py
- backend/tests/conftest.py: _BACKEND; _TEST_TIMEOUT; class _TestTimeout(Exception); _TEMPLATE; client(); test_client(); db(); db_session(); session(); override_get_db()
- backend/tests/test_ai_service.py: class TestGenerateReportSections(); class TestParseJsonResponse(); class TestGetEmptySections()
- backend/tests/test_models.py: class TestProspectDraft(); class TestResearchReport(); class TestActivityEvent()
- backend/tests/test_prospect_drafts.py: class TestListProspectDrafts(); class TestCreateProspectDraft(); class TestGetProspectDraft(); class TestUpdateProspectDraft(); class TestDeleteProspectDraft(); class TestGetDraftActivity(); class TestGenerateReportFromDraft()
- backend/tests/test_research_reports.py: class TestListResearchReports(); class TestGetReportStats(); class TestCreateResearchReport(); class TestGetResearchReport(); class TestUpdateResearchReport(); class TestDeleteResearchReport(); class TestRegenerateReport(); class TestUpdateReviewStatus(); class TestGetReportActivity()
- backend/tests/test_schemas.py: class TestConflictItem(); class TestProspectDraftCreate(); class TestProspectDraftResponse(); class TestProspectDraftListResponse(); class TestReportCreate(); class TestReportUpdate(); class TestReportSections(); class TestSectionModels(); class TestReportStats(); class TestActivityEventResponse()
- backend/tests/test_zz_api_smoke.py: _OFFLINE; QUARANTINED_PATHS; _EXTERNAL; _POSTGRES_ONLY; smoke_client(); test_the_app_imports(); test_get_route_answers_without_a_server_error(smoke_client, path)
### frontend
- frontend/src/App.jsx: App
- frontend/src/App.smoke.test.jsx
- frontend/src/App.test.jsx
- frontend/src/components/AccessLimitDialog.jsx: AccessLimitDialog
- frontend/src/components/AlertCard.jsx: AlertCard
- frontend/src/components/AlertCard.test.jsx
- frontend/src/components/ConflictCallout.jsx: ConflictCallout
- frontend/src/components/ConflictCallout.test.jsx
- frontend/src/components/DraftHistoryTimeline.jsx: DraftHistoryTimeline
- frontend/src/components/EditProspectDialog.jsx: EditProspectDialog
- frontend/src/components/EmptyState.jsx: EmptyState
- frontend/src/components/ErrorState.jsx: ErrorState
- frontend/src/components/Layout.jsx: Layout
- frontend/src/components/LoadingSpinner.jsx: LoadingSpinner
- frontend/src/components/ProspectForm.jsx: ProspectForm
- frontend/src/components/ReportsTable.jsx: ReportsTable
- frontend/src/components/ResearchReportTabs.jsx: ResearchReportTabs
- frontend/src/components/SectionTable.jsx: SectionTable
- frontend/src/main.jsx
- frontend/src/pages/DraftDetailsPage.jsx: DraftDetailsPage
- frontend/src/pages/DraftDetailsPage.test.jsx
- frontend/src/pages/ProspectProfilePage.jsx: ProspectProfilePage
- frontend/src/pages/ProspectProfilePage.test.jsx
- frontend/src/pages/ResearchReportPage.defect.test.jsx
- frontend/src/pages/ResearchReportPage.jsx: ResearchReportPage
- frontend/src/pages/ResearchReportPage.repair.test.jsx
- frontend/src/pages/ResearchReportPage.test.jsx
- frontend/src/pages/ResearchReportsPage.jsx: ResearchReportsPage
- frontend/src/pages/ResearchReportsPage.test.jsx
- frontend/src/services/api.js: api | calls GET /health, GET /prospect-drafts, GET /prospect-drafts/{}, DELETE /prospect-drafts/{}, GET /prospect-drafts/{}/activity, GET /prospect-drafts/{}/generate, GET /research-reports/stats, GET /research-reports
- frontend/src/services/http.js: API_BASE; request; http
- frontend/src/test/setup.js
- frontend/vite.config.js
