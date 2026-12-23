---
type: Architecture
title: m_agent architecture
description: Stack, components, API, data model, screens and file map of m_agent.
tags:
- architecture
- overview
stack:
- FastAPI
- SQLAlchemy
- Pydantic
- pandas
- React
- Vite
- axios
- React Router
- Recharts
- Docker
- PostgreSQL
files_documented: 71
generated:
  by: agentic-sdlc/knowledge-1
  at: '2026-12-23T05:52:11Z'
status: stable
---

# Overview

m_agent has 71 documented source files built with FastAPI, SQLAlchemy, Pydantic, pandas, React, Vite, axios, React Router, Recharts, Docker, PostgreSQL.

Start here, then open a file's doc for every function in it. Each doc links back to its source path; read the source only when the doc is not enough.

# Components

| Part | Files | Entry points |
|------|-------|--------------|
| `(repository root)` | 1 | - |
| `backend` | 30 | [`backend/app/main.py`](/files/backend/app/main.py.md) |
| `frontend` | 40 | [`frontend/src/App.jsx`](/files/frontend/src/App.jsx.md), [`frontend/src/main.jsx`](/files/frontend/src/main.jsx.md), [`frontend/src/pages/DraftDetailsPage.test.jsx`](/files/frontend/src/pages/DraftDetailsPage.test.jsx.md) |

# API endpoints

| Method | Path | File |
|--------|------|------|
| GET | `/` | [`backend/app/main.py`](/files/backend/app/main.py.md) |
| GET | `/api/health` | [`backend/app/main.py`](/files/backend/app/main.py.md) |
| GET | `/api/prospect-drafts` | [`backend/app/routers/prospect_drafts.py`](/files/backend/app/routers/prospect_drafts.py.md) |
| POST | `/api/prospect-drafts` | [`backend/app/routers/prospect_drafts.py`](/files/backend/app/routers/prospect_drafts.py.md) |
| DELETE | `/api/prospect-drafts/{draft_id}` | [`backend/app/routers/prospect_drafts.py`](/files/backend/app/routers/prospect_drafts.py.md) |
| GET | `/api/prospect-drafts/{draft_id}` | [`backend/app/routers/prospect_drafts.py`](/files/backend/app/routers/prospect_drafts.py.md) |
| PUT | `/api/prospect-drafts/{draft_id}` | [`backend/app/routers/prospect_drafts.py`](/files/backend/app/routers/prospect_drafts.py.md) |
| GET | `/api/prospect-drafts/{draft_id}/activity` | [`backend/app/routers/prospect_drafts.py`](/files/backend/app/routers/prospect_drafts.py.md) |
| POST | `/api/prospect-drafts/{draft_id}/generate` | [`backend/app/routers/prospect_drafts.py`](/files/backend/app/routers/prospect_drafts.py.md) |
| GET | `/api/research-reports` | [`backend/app/routers/research_reports.py`](/files/backend/app/routers/research_reports.py.md) |
| POST | `/api/research-reports` | [`backend/app/routers/research_reports.py`](/files/backend/app/routers/research_reports.py.md) |
| GET | `/api/research-reports/stats` | [`backend/app/routers/research_reports.py`](/files/backend/app/routers/research_reports.py.md) |
| DELETE | `/api/research-reports/{report_id}` | [`backend/app/routers/research_reports.py`](/files/backend/app/routers/research_reports.py.md) |
| GET | `/api/research-reports/{report_id}` | [`backend/app/routers/research_reports.py`](/files/backend/app/routers/research_reports.py.md) |
| PUT | `/api/research-reports/{report_id}` | [`backend/app/routers/research_reports.py`](/files/backend/app/routers/research_reports.py.md) |
| GET | `/api/research-reports/{report_id}/activity` | [`backend/app/routers/research_reports.py`](/files/backend/app/routers/research_reports.py.md) |
| POST | `/api/research-reports/{report_id}/generate` | [`backend/app/routers/research_reports.py`](/files/backend/app/routers/research_reports.py.md) |
| PATCH | `/api/research-reports/{report_id}/review-status` | [`backend/app/routers/research_reports.py`](/files/backend/app/routers/research_reports.py.md) |
| GET | `/health` | [`backend/app/main.py`](/files/backend/app/main.py.md) |
| GET | `/{full_path:path}` | [`backend/app/main.py`](/files/backend/app/main.py.md) |

# Data model

| Table | Model | Columns | File |
|-------|-------|---------|------|
| `researchai_activity_events` | `ActivityEvent` | id, draft_id, report_id, title, text, created_at | [`backend/app/models/activity_event.py`](/files/backend/app/models/activity_event.py.md) |
| `researchai_prospect_drafts` | `ProspectDraft` | id, company_name, company_website, industry_domain, operating_regions, contact_person, known_business_requirements, research_instructions, research_depth, status, conflicts_detected, created_by_email | [`backend/app/models/prospect_draft.py`](/files/backend/app/models/prospect_draft.py.md) |
| `researchai_research_reports` | `ResearchReport` | id, company_name, company_website, industry_domain, operating_regions, contact_person, known_business_requirements, research_instructions, research_depth, status, review_status, source_status | [`backend/app/models/research_report.py`](/files/backend/app/models/research_report.py.md) |

# Screens

| URL | Component | File |
|-----|-----------|------|
| `reports` | `ResearchReportsPage` | [`frontend/src/pages/ResearchReportsPage.jsx`](/files/frontend/src/pages/ResearchReportsPage.jsx.md) |
| `reports/:reportId` | `ResearchReportPage` | [`frontend/src/pages/ResearchReportPage.jsx`](/files/frontend/src/pages/ResearchReportPage.jsx.md) |
| `drafts/:draftId` | `DraftDetailsPage` | [`frontend/src/pages/DraftDetailsPage.jsx`](/files/frontend/src/pages/DraftDetailsPage.jsx.md) |
| `*` | `NotFoundPage` | [`frontend/src/App.jsx`](/files/frontend/src/App.jsx.md) |
| `/drafts/:draftId` | `DraftDetailsPage` | [`frontend/src/pages/DraftDetailsPage.jsx`](/files/frontend/src/pages/DraftDetailsPage.jsx.md) |
| `/drafts/:draftId` | `DraftDetailsPage` | [`frontend/src/pages/DraftDetailsPage.jsx`](/files/frontend/src/pages/DraftDetailsPage.jsx.md) |
| `/` | `ProspectProfilePage` | [`frontend/src/pages/ProspectProfilePage.jsx`](/files/frontend/src/pages/ProspectProfilePage.jsx.md) |
| `/reports/:reportId` | `h1` | [`frontend/src/pages/ProspectProfilePage.test.jsx`](/files/frontend/src/pages/ProspectProfilePage.test.jsx.md) |
| `/drafts/:draftId` | `h1` | [`frontend/src/pages/ProspectProfilePage.test.jsx`](/files/frontend/src/pages/ProspectProfilePage.test.jsx.md) |
| `/reports/:reportId` | `ResearchReportPage` | [`frontend/src/pages/ResearchReportPage.jsx`](/files/frontend/src/pages/ResearchReportPage.jsx.md) |
| `/reports` | `h1` | [`frontend/src/pages/ResearchReportPage.test.jsx`](/files/frontend/src/pages/ResearchReportPage.test.jsx.md) |
| `/reports` | `ResearchReportsPage` | [`frontend/src/pages/ResearchReportsPage.jsx`](/files/frontend/src/pages/ResearchReportsPage.jsx.md) |
| `/reports/:reportId` | `h1` | [`frontend/src/pages/ResearchReportsPage.test.jsx`](/files/frontend/src/pages/ResearchReportsPage.test.jsx.md) |
| `/` | `h1` | [`frontend/src/pages/ResearchReportsPage.test.jsx`](/files/frontend/src/pages/ResearchReportsPage.test.jsx.md) |
| `/reports/:reportId` | `ResearchReportPage` | [`frontend/src/pages/ResearchReportPage.jsx`](/files/frontend/src/pages/ResearchReportPage.jsx.md) |
| `/reports/:reportId` | `ResearchReportPage` | [`frontend/src/pages/ResearchReportPage.jsx`](/files/frontend/src/pages/ResearchReportPage.jsx.md) |

# File map

Every documented file, grouped by folder: path, role and a short description.

## Repository root

| File | Role | Description |
|------|------|-------------|
| [`Dockerfile`](/files/Dockerfile.md) | Container build | Builds the container image from node:20-slim, python:3.11-slim; starts with ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "3000"]. |

## `backend/`

| File | Role | Description |
|------|------|-------------|
| [`backend/requirements.txt`](/files/backend/requirements.txt.md) | Python dependencies | Python packages: fastapi, uvicorn, pydantic, pydantic-settings, sqlalchemy, alembic, psycopg2-binary, python-multipart, python-dotenv, httpx, boto3,… |
| [`backend/secretsmanager.py`](/files/backend/secretsmanager.py.md) | Python module | Python module: `_sanitize_db_url`, `get_secret`, `get_bedrock_model_id`, `get_aws_region` and 1 more. |

## `backend/app/`

| File | Role | Description |
|------|------|-------------|
| [`backend/app/__init__.py`](/files/backend/app/__init__.py.md) | Python module | Package init. |
| [`backend/app/agentic_db_schema.py`](/files/backend/app/agentic_db_schema.py.md) | Python module | Python module (agentic_db_schema.py). |
| [`backend/app/database.py`](/files/backend/app/database.py.md) | Database connection | Configures the SQLAlchemy engine, session factory, declarative model base, database session dependency, and PostgreSQL build schema. |
| [`backend/app/main.py`](/files/backend/app/main.py.md) | Application entry point | Initializes the FastAPI application, prepares database tables, and serves health and frontend routes. |
| [`backend/app/secretsmanager.py`](/files/backend/app/secretsmanager.py.md) | Python module | Python module: `_sanitize_db_url`, `get_secret`, `get_bedrock_model_id`, `get_aws_region` and 1 more. |
| [`backend/app/seed.py`](/files/backend/app/seed.py.md) | Seed data | Seed data: `seed_data`, `_seed_drafts`, `_seed_reports`, `_seed_activity_events` and 2 more. |

## `backend/app/models/`

| File | Role | Description |
|------|------|-------------|
| [`backend/app/models/__init__.py`](/files/backend/app/models/__init__.py.md) | Database models | Imports and exposes the ActivityEvent, ProspectDraft, and ResearchReport database models. |
| [`backend/app/models/activity_event.py`](/files/backend/app/models/activity_event.py.md) | Database models | Defines the SQLAlchemy model for activity timeline entries associated with prospect drafts and research reports. |
| [`backend/app/models/prospect_draft.py`](/files/backend/app/models/prospect_draft.py.md) | Database models | Defines the SQLAlchemy model that stores prospect intake drafts and their research details. |
| [`backend/app/models/research_report.py`](/files/backend/app/models/research_report.py.md) | Database models | Defines the SQLAlchemy model and database table for research reports, including prospect details, report sections, status fields, and timestamps. |

## `backend/app/routers/`

| File | Role | Description |
|------|------|-------------|
| [`backend/app/routers/__init__.py`](/files/backend/app/routers/__init__.py.md) | Python module | Package init. |
| [`backend/app/routers/prospect_drafts.py`](/files/backend/app/routers/prospect_drafts.py.md) | API routes | Defines API routes for creating, listing, updating, deleting, and converting prospect drafts, including their activity. |
| [`backend/app/routers/research_reports.py`](/files/backend/app/routers/research_reports.py.md) | API routes | Defines API routes for listing, creating, reading, updating, deleting, and managing research reports and their activity. |

## `backend/app/schemas/`

| File | Role | Description |
|------|------|-------------|
| [`backend/app/schemas/__init__.py`](/files/backend/app/schemas/__init__.py.md) | Request/response schemas | Re-exports the activity-event, prospect-draft, and research-report schemas from the schemas package. |
| [`backend/app/schemas/activity_event.py`](/files/backend/app/schemas/activity_event.py.md) | Request/response schemas | Defines the response schema for activity events associated with drafts or reports. |
| [`backend/app/schemas/prospect_draft.py`](/files/backend/app/schemas/prospect_draft.py.md) | Request/response schemas | Defines request and response schemas for creating and returning prospect drafts. |
| [`backend/app/schemas/research_report.py`](/files/backend/app/schemas/research_report.py.md) | Request/response schemas | Defines request and response schemas for research reports and their report sections. |

## `backend/app/services/`

| File | Role | Description |
|------|------|-------------|
| [`backend/app/services/__init__.py`](/files/backend/app/services/__init__.py.md) | Business logic (service) | Initializes the services package for business-logic modules. |
| [`backend/app/services/ai_service.py`](/files/backend/app/services/ai_service.py.md) | Business logic (service) | Builds research-report prompts and obtains structured report sections from AWS Bedrock. |
| [`backend/app/services/forecasting.py`](/files/backend/app/services/forecasting.py.md) | Business logic (service) | Provides time-series forecasting, anomaly detection, and forecast-accuracy calculations for analytics projects. |

## `backend/tests/`

| File | Role | Description |
|------|------|-------------|
| [`backend/tests/__init__.py`](/files/backend/tests/__init__.py.md) | Tests | Package init. |
| [`backend/tests/conftest.py`](/files/backend/tests/conftest.py.md) | Tests | Backend test setup, written by the pipeline (AGENTIC_SDLC_TEST_HARNESS). |
| [`backend/tests/test_ai_service.py`](/files/backend/tests/test_ai_service.py.md) | Tests | Tests: `TestGenerateReportSections`, `TestParseJsonResponse`, `TestGetEmptySections`. |
| [`backend/tests/test_models.py`](/files/backend/tests/test_models.py.md) | Database models | Tests the database model defaults, field storage, status updates, and activity-event relationships. |
| [`backend/tests/test_prospect_drafts.py`](/files/backend/tests/test_prospect_drafts.py.md) | Tests | Tests: `TestListProspectDrafts`, `TestCreateProspectDraft`, `TestGetProspectDraft`, `TestUpdateProspectDraft` and 3 more. |
| [`backend/tests/test_research_reports.py`](/files/backend/tests/test_research_reports.py.md) | Tests | Tests: `TestListResearchReports`, `TestGetReportStats`, `TestCreateResearchReport`, `TestGetResearchReport` and 5 more. |
| [`backend/tests/test_schemas.py`](/files/backend/tests/test_schemas.py.md) | Request/response schemas | Tests validation and construction of prospect-draft, research-report, and related response schemas. |
| [`backend/tests/test_zz_api_smoke.py`](/files/backend/tests/test_zz_api_smoke.py.md) | Tests | API smoke tests, written by the pipeline (AGENTIC_SDLC_API_SMOKE). |

## `frontend/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/index.html`](/files/frontend/index.html.md) | HTML page | HTML page titled "Market Research". |
| [`frontend/package.json`](/files/frontend/package.json.md) | Node package manifest | Package `m-agent-frontend` v1.0.0; dependencies: axios, react, react-dom, react-router-dom, recharts; scripts: dev, build, test |
| [`frontend/vite.config.js`](/files/frontend/vite.config.js.md) | Build/tool configuration | Build/tool configuration (vite.config.js). |

## `frontend/scripts/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/scripts/agentic-syntax-check.cjs`](/files/frontend/scripts/agentic-syntax-check.cjs.md) | Script | Script (agentic-syntax-check.cjs). |

## `frontend/src/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/App.jsx`](/files/frontend/src/App.jsx.md) | App shell and routing | Defines the application shell and routes for prospect profiles, research reports, drafts, and unavailable pages. |
| [`frontend/src/App.smoke.test.jsx`](/files/frontend/src/App.smoke.test.jsx.md) | Tests | Render smoke test (generated by the pipeline — deterministic). |
| [`frontend/src/App.test.jsx`](/files/frontend/src/App.test.jsx.md) | Tests | Tests (App.test.jsx). |
| [`frontend/src/agentic-base.css`](/files/frontend/src/agentic-base.css.md) | Stylesheet | Styles. |
| [`frontend/src/design-system.css`](/files/frontend/src/design-system.css.md) | Stylesheet | Styles for .ds-body, .tone-success, .tone-info, .ds-app, .ds-sidebar, .ds-brand, .ds-brand-mark, .ds-brand-name. |
| [`frontend/src/design-tokens.css`](/files/frontend/src/design-tokens.css.md) | Stylesheet | Styles. |
| [`frontend/src/main.jsx`](/files/frontend/src/main.jsx.md) | Frontend entry point | Frontend entry point (main.jsx). |

## `frontend/src/components/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/components/AccessLimitDialog.jsx`](/files/frontend/src/components/AccessLimitDialog.jsx.md) | UI component | Displays a warning that the app does not enforce report access permissions. |
| [`frontend/src/components/AlertCard.jsx`](/files/frontend/src/components/AlertCard.jsx.md) | UI component | UI component: `AlertCard`. |
| [`frontend/src/components/AlertCard.test.jsx`](/files/frontend/src/components/AlertCard.test.jsx.md) | UI component | UI component (AlertCard.test.jsx). |
| [`frontend/src/components/ConflictCallout.jsx`](/files/frontend/src/components/ConflictCallout.jsx.md) | UI component | Displays supplied conflicting details in a warning callout and optionally offers a correction action. |
| [`frontend/src/components/ConflictCallout.test.jsx`](/files/frontend/src/components/ConflictCallout.test.jsx.md) | UI component | UI component (ConflictCallout.test.jsx). |
| [`frontend/src/components/DraftHistoryTimeline.jsx`](/files/frontend/src/components/DraftHistoryTimeline.jsx.md) | UI component | Loads and displays activity events for a prospect draft, with loading, empty, and retryable error states. |
| [`frontend/src/components/EditProspectDialog.jsx`](/files/frontend/src/components/EditProspectDialog.jsx.md) | UI component | Renders a dialog for editing prospect details and submitting the changes through a callback. |
| [`frontend/src/components/EmptyState.jsx`](/files/frontend/src/components/EmptyState.jsx.md) | UI component | Displays an empty-state message with an optional action button. |
| [`frontend/src/components/ErrorState.jsx`](/files/frontend/src/components/ErrorState.jsx.md) | UI component | Displays an error message with an optional retry button. |
| [`frontend/src/components/Layout.jsx`](/files/frontend/src/components/Layout.jsx.md) | UI component | Renders the application shell and navigation, and provides a global search across screens, research reports, and prospect drafts. |
| [`frontend/src/components/LoadingSpinner.jsx`](/files/frontend/src/components/LoadingSpinner.jsx.md) | UI component | UI component: `LoadingSpinner`. |
| [`frontend/src/components/ProspectForm.jsx`](/files/frontend/src/components/ProspectForm.jsx.md) | UI component | Renders a form for entering prospect details and saving a draft or starting research. |
| [`frontend/src/components/ReportsTable.jsx`](/files/frontend/src/components/ReportsTable.jsx.md) | UI component | Displays, filters, and paginates research reports, with controls for opening, retrying, and deleting them. |
| [`frontend/src/components/ResearchReportTabs.jsx`](/files/frontend/src/components/ResearchReportTabs.jsx.md) | UI component | UI component: `ResearchReportTabs`, `handleTabChange`. |
| [`frontend/src/components/SectionTable.jsx`](/files/frontend/src/components/SectionTable.jsx.md) | UI component | Renders a titled table of supplied rows and columns, with an optional action button and an empty-state message. |

## `frontend/src/pages/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/pages/DraftDetailsPage.jsx`](/files/frontend/src/pages/DraftDetailsPage.jsx.md) | Page (screen) | Displays a prospect draft's details and conflict information, with controls to edit, generate a report from, or discard the draft. |
| [`frontend/src/pages/DraftDetailsPage.test.jsx`](/files/frontend/src/pages/DraftDetailsPage.test.jsx.md) | App shell and routing | Tests that DraftDetailsPage displays fetched draft details and activity and opens an edit form with the draft's current values. |
| [`frontend/src/pages/ProspectProfilePage.jsx`](/files/frontend/src/pages/ProspectProfilePage.jsx.md) | Page (screen) | Displays the prospect profile form and report counts, allowing users to save a prospect draft or start research. |
| [`frontend/src/pages/ProspectProfilePage.test.jsx`](/files/frontend/src/pages/ProspectProfilePage.test.jsx.md) | App shell and routing | Tests the Prospect Profile page’s report counts, intake fields, validation, report creation, and navigation behavior. |
| [`frontend/src/pages/ResearchReportPage.defect.test.jsx`](/files/frontend/src/pages/ResearchReportPage.defect.test.jsx.md) | App shell and routing | Tests that ResearchReportPage displays the industry confirmation action and supplied-requirements label in their respective tabs. |
| [`frontend/src/pages/ResearchReportPage.jsx`](/files/frontend/src/pages/ResearchReportPage.jsx.md) | Page (screen) | Displays a research report, its prospect details and analysis sections, and controls for editing, generating, reviewing, and deleting it. |
| [`frontend/src/pages/ResearchReportPage.repair.test.jsx`](/files/frontend/src/pages/ResearchReportPage.repair.test.jsx.md) | App shell and routing | Tests research report section headings, empty states, and review actions in ResearchReportPage. |
| [`frontend/src/pages/ResearchReportPage.test.jsx`](/files/frontend/src/pages/ResearchReportPage.test.jsx.md) | App shell and routing | Tests loading and displaying a research report, navigating report tabs, updating review status, and recovering from load errors. |
| [`frontend/src/pages/ResearchReportsPage.jsx`](/files/frontend/src/pages/ResearchReportsPage.jsx.md) | Page (screen) | Displays research reports and report counts, with search, status filtering, and actions to open, retry, or delete reports. |
| [`frontend/src/pages/ResearchReportsPage.test.jsx`](/files/frontend/src/pages/ResearchReportsPage.test.jsx.md) | App shell and routing | Tests the research reports list’s data and counts, loading and empty states, report navigation, and retry behavior after an error. |

## `frontend/src/services/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/services/api.js`](/files/frontend/src/services/api.js.md) | API client | Defines frontend API methods for health checks, prospect drafts, research reports, report generation, review status, and activity. |
| [`frontend/src/services/http.js`](/files/frontend/src/services/http.js.md) | API client | Provides the shared HTTP request helper for building API URLs, sending requests, parsing responses, and reporting errors. |

## `frontend/src/styles/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/styles/app.css`](/files/frontend/src/styles/app.css.md) | Stylesheet | Styles for .ds-root, .look-elevated, .btn-pill, .pattern-mesh, .ds-app, .nav-top, .ds-floatbar, .ds-brand. |

## `frontend/src/test/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/test/setup.js`](/files/frontend/src/test/setup.js.md) | Script | Script (setup.js). |
