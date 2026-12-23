---
type: Source File
title: backend/tests/test_schemas.py
description: Tests validation and construction of prospect-draft, research-report, and related response schemas.
resource: backend/tests/test_schemas.py
tags:
- python
- request-response-schemas
role: Request/response schemas
language: python
lines: 432
symbols: 43
source_sha256: f0670f0d69fbd9a58272153e71f148b08b912de91413a5ff708d12fbad13cbff
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Tests validation and construction of prospect-draft, research-report, and related response schemas.

# Functions and classes

### `TestConflictItem` — class · line 35

```
class TestConflictItem
```

Groups tests for constructing the ConflictItem schema.

#### `TestConflictItem.test_creates_conflict_item` — method · line 38

```
def test_creates_conflict_item(self)
```

Creates a ConflictItem with a field name and message, then checks that both values are retained.

### `TestProspectDraftCreate` — class · line 45

```
class TestProspectDraftCreate
```

Groups tests for validating ProspectDraftCreate input.

#### `TestProspectDraftCreate.test_creates_with_company_name` — method · line 48

```
def test_creates_with_company_name(self)
```

Creates a ProspectDraftCreate with company_name and checks that the default research_depth is standard.

#### `TestProspectDraftCreate.test_creates_with_company_website` — method · line 54

```
def test_creates_with_company_website(self)
```

Creates a ProspectDraftCreate with company_website and checks that the website is retained.

#### `TestProspectDraftCreate.test_rejects_without_company_identifier` — method · line 59

```
def test_rejects_without_company_identifier(self)
```

Attempts to create a ProspectDraftCreate without company_name or company_website and checks that validation fails with a company-identifier error.

#### `TestProspectDraftCreate.test_accepts_all_fields` — method · line 66

```
def test_accepts_all_fields(self)
```

Creates a ProspectDraftCreate with company details and research settings, then checks the supplied company_name and research_depth.

#### `TestProspectDraftCreate.test_rejects_invalid_research_depth` — method · line 81

```
def test_rejects_invalid_research_depth(self)
```

Attempts to create a ProspectDraftCreate with an unsupported research_depth and checks that validation fails.

### `TestProspectDraftResponse` — class · line 90

```
class TestProspectDraftResponse
```

Groups tests for the ProspectDraftResponse schema.

#### `TestProspectDraftResponse.test_validates_from_attributes` — method · line 93

```
def test_validates_from_attributes(self)
```

Builds a ProspectDraft model and validates it as a ProspectDraftResponse, then checks its id and company_name.

### `TestProspectDraftListResponse` — class · line 113

```
class TestProspectDraftListResponse
```

Groups tests for the ProspectDraftListResponse schema.

#### `TestProspectDraftListResponse.test_creates_list_response` — method · line 116

```
def test_creates_list_response(self)
```

Creates a ProspectDraftListResponse with an empty items list and total zero, then checks both values.

### `TestReportCreate` — class · line 123

```
class TestReportCreate
```

Groups tests for validating ReportCreate input.

#### `TestReportCreate.test_creates_with_required_fields` — method · line 126

```
def test_creates_with_required_fields(self)
```

Creates a ReportCreate with company_name and checks that the default research_depth is standard.

#### `TestReportCreate.test_requires_company_name` — method · line 132

```
def test_requires_company_name(self)
```

Attempts to create a ReportCreate without company_name and checks that validation fails.

#### `TestReportCreate.test_accepts_all_fields` — method · line 137

```
def test_accepts_all_fields(self)
```

Creates a ReportCreate with company details and research settings, then checks the supplied company_name and research_depth.

### `TestReportUpdate` — class · line 153

```
class TestReportUpdate
```

Groups tests for validating ReportUpdate input.

#### `TestReportUpdate.test_creates_empty_update` — method · line 156

```
def test_creates_empty_update(self)
```

Creates a ReportUpdate without supplied fields and checks that company_name is None.

#### `TestReportUpdate.test_accepts_partial_fields` — method · line 161

```
def test_accepts_partial_fields(self)
```

Creates a ReportUpdate with company_name only and checks that it retains the name while company_website is None.

### `TestReportSections` — class · line 168

```
class TestReportSections
```

Groups tests for constructing the ReportSections schema.

#### `TestReportSections.test_creates_empty_sections` — method · line 171

```
def test_creates_empty_sections(self)
```

Creates ReportSections without section data and checks that company_profile_topics and recommendations are empty lists.

#### `TestReportSections.test_accepts_all_section_types` — method · line 178

```
def test_accepts_all_section_types(self)
```

Creates ReportSections with the supported section types and checks that the supplied section data is accepted.

### `TestSectionModels` — class · line 206

```
class TestSectionModels
```

Groups tests for validating the individual research-report section schemas.

#### `TestSectionModels.test_company_profile_topic` — method · line 209

```
def test_company_profile_topic(self)
```

Creates a CompanyProfileTopic and checks that its topic data is accepted.

#### `TestSectionModels.test_company_profile_topic_rejects_invalid_evidence` — method · line 221

```
def test_company_profile_topic_rejects_invalid_evidence(self)
```

Creates a CompanyProfileTopic with an unsupported evidence value and checks that validation fails.

#### `TestSectionModels.test_industry_review_dimension` — method · line 232

```
def test_industry_review_dimension(self)
```

Creates an IndustryReviewDimension and checks that its dimension data is accepted.

#### `TestSectionModels.test_global_market_trend` — method · line 243

```
def test_global_market_trend(self)
```

Creates a GlobalMarketTrend and checks that its trend data is accepted.

#### `TestSectionModels.test_global_market_trend_rejects_invalid_scope` — method · line 255

```
def test_global_market_trend_rejects_invalid_scope(self)
```

Creates a GlobalMarketTrend with an unsupported scope and checks that validation fails.

#### `TestSectionModels.test_inferred_requirement` — method · line 267

```
def test_inferred_requirement(self)
```

Creates an InferredRequirement and checks that its requirement data is accepted.

#### `TestSectionModels.test_business_challenge` — method · line 278

```
def test_business_challenge(self)
```

Creates a BusinessChallenge and checks that its challenge data is accepted.

#### `TestSectionModels.test_solution_assessment` — method · line 289

```
def test_solution_assessment(self)
```

Creates a SolutionAssessment and checks that its assessment data is accepted.

#### `TestSectionModels.test_solution_assessment_rejects_invalid_advantages` — method · line 304

```
def test_solution_assessment_rejects_invalid_advantages(self)
```

Creates a SolutionAssessment with an unsupported advantages value and checks that validation fails.

#### `TestSectionModels.test_competitor_review_dimension` — method · line 318

```
def test_competitor_review_dimension(self)
```

Creates a CompetitorReviewDimension and checks that its dimension data is accepted.

#### `TestSectionModels.test_feasibility_dimension` — method · line 329

```
def test_feasibility_dimension(self)
```

Creates a FeasibilityDimension and checks that its dimension data is accepted.

#### `TestSectionModels.test_feasibility_dependency` — method · line 341

```
def test_feasibility_dependency(self)
```

Creates a FeasibilityDependency and checks that its dependency data is accepted.

#### `TestSectionModels.test_risk_review_item` — method · line 352

```
def test_risk_review_item(self)
```

Creates a RiskReviewItem and checks that its risk data is accepted.

#### `TestSectionModels.test_opportunity_area` — method · line 363

```
def test_opportunity_area(self)
```

Creates an OpportunityArea and checks that its opportunity data is accepted.

#### `TestSectionModels.test_final_assessment` — method · line 374

```
def test_final_assessment(self)
```

Creates a FinalAssessment and checks that its assessment data is accepted.

#### `TestSectionModels.test_recommendation` — method · line 384

```
def test_recommendation(self)
```

Creates a Recommendation and checks that its recommendation data is accepted.

### `TestReportStats` — class · line 395

```
class TestReportStats
```

Groups tests for the ReportStats schema.

#### `TestReportStats.test_creates_stats` — method · line 398

```
def test_creates_stats(self)
```

Test that stats can be created.

### `TestActivityEventResponse` — class · line 412

```
class TestActivityEventResponse
```

Tests for ActivityEventResponse schema.

#### `TestActivityEventResponse.test_validates_from_attributes` — method · line 415

```
def test_validates_from_attributes(self)
```

Test that response can be created from ORM model.

# Dependencies

Project files this file uses:

- [backend/app/schemas/prospect_draft.py](/files/backend/app/schemas/prospect_draft.py.md)
- [backend/app/schemas/research_report.py](/files/backend/app/schemas/research_report.py.md)
- [backend/app/schemas/activity_event.py](/files/backend/app/schemas/activity_event.py.md)

Libraries: `pytest`, `pydantic`

# Related

- [Architecture overview](/architecture.md)
