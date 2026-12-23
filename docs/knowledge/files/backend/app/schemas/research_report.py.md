---
type: Source File
title: backend/app/schemas/research_report.py
description: Defines request and response schemas for research reports and their report sections.
resource: backend/app/schemas/research_report.py
tags:
- python
- request-response-schemas
role: Request/response schemas
language: python
lines: 394
symbols: 42
source_sha256: 01ce3a1a1c4dee3f96d960c87752809e037bb9f2960b87b9f5ae285f19edcf64
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Defines request and response schemas for research reports and their report sections.

# Functions and classes

### `_agentic_lenient_value` — function · line 12

```
def _agentic_lenient_value(cls, name, value)
```

Takes a schema class, field name, and value and converts compatible database values to the declared field type before validation, including numeric, date, and JSON-string values.

### `ConflictItem` — class · line 59

```
class ConflictItem(BaseModel)
```

Defines a from-attributes schema for a conflict item's field and message.

### `ReportCreate` — class · line 66

```
class ReportCreate(BaseModel)
```

Defines validated input for creating a research report, requiring company_name and allowing company details and a standard or detailed research_depth.

### `ReportUpdate` — class · line 79

```
class ReportUpdate(BaseModel)
```

Defines optional company-detail fields for partially updating a research report.

### `CompanyProfileTopic` — class · line 91

```
class CompanyProfileTopic(BaseModel)
```

Defines the fields of a company-profile topic, including topic, finding, evidence, and next_step.

#### `CompanyProfileTopic._agentic_lenient` — method · line 102

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and validation information and applies _agentic_lenient_value before CompanyProfileTopic validates the field.

### `IndustryReviewDimension` — class · line 106

```
class IndustryReviewDimension(BaseModel)
```

Defines the fields of an industry-review dimension, including topic, finding, evidence, and next_step.

#### `IndustryReviewDimension._agentic_lenient` — method · line 117

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and validation information and applies _agentic_lenient_value before IndustryReviewDimension validates the field.

### `GlobalMarketTrend` — class · line 121

```
class GlobalMarketTrend(BaseModel)
```

Defines the fields of a global-market trend, including a restricted scope, topic, finding, evidence, and next_step.

#### `GlobalMarketTrend._agentic_lenient` — method · line 133

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and validation information and applies _agentic_lenient_value before GlobalMarketTrend validates the field.

### `InferredRequirement` — class · line 137

```
class InferredRequirement(BaseModel)
```

Defines an inferred requirement with topic, basis, status, and next_step fields.

#### `InferredRequirement._agentic_lenient` — method · line 148

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and validation information and applies _agentic_lenient_value before InferredRequirement validates the field.

### `BusinessChallenge` — class · line 152

```
class BusinessChallenge(BaseModel)
```

Defines the data fields for a business challenge in a research report.

#### `BusinessChallenge._agentic_lenient` — method · line 163

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and validation information and applies _agentic_lenient_value before BusinessChallenge validates the field.

### `SolutionAssessment` — class · line 167

```
class SolutionAssessment(BaseModel)
```

Defines the data fields for assessing a solution in a research report.

#### `SolutionAssessment._agentic_lenient` — method · line 181

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and validation information and applies _agentic_lenient_value before SolutionAssessment validates the field.

### `CompetitorReviewDimension` — class · line 185

```
class CompetitorReviewDimension(BaseModel)
```

Defines the data fields for a competitor-review dimension in a research report.

#### `CompetitorReviewDimension._agentic_lenient` — method · line 196

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and validation information and applies _agentic_lenient_value before CompetitorReviewDimension validates the field.

### `FeasibilityDimension` — class · line 200

```
class FeasibilityDimension(BaseModel)
```

Defines the data fields for a feasibility dimension in a research report.

#### `FeasibilityDimension._agentic_lenient` — method · line 211

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and validation information and applies _agentic_lenient_value before FeasibilityDimension validates the field.

### `FeasibilityDependency` — class · line 215

```
class FeasibilityDependency(BaseModel)
```

Defines the data fields for a feasibility dependency in a research report.

#### `FeasibilityDependency._agentic_lenient` — method · line 226

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and validation information and applies _agentic_lenient_value before FeasibilityDependency validates the field.

### `RiskReviewItem` — class · line 230

```
class RiskReviewItem(BaseModel)
```

Defines the data fields for a risk-review item in a research report.

#### `RiskReviewItem._agentic_lenient` — method · line 241

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and validation information and applies _agentic_lenient_value before RiskReviewItem validates the field.

### `OpportunityArea` — class · line 245

```
class OpportunityArea(BaseModel)
```

Defines the data fields for an opportunity area in a research report.

#### `OpportunityArea._agentic_lenient` — method · line 256

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and validation information and applies _agentic_lenient_value before OpportunityArea validates the field.

### `FinalAssessment` — class · line 260

```
class FinalAssessment(BaseModel)
```

Defines the data fields for a research report's final assessment.

#### `FinalAssessment._agentic_lenient` — method · line 270

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and validation information and applies _agentic_lenient_value before FinalAssessment validates the field.

### `Recommendation` — class · line 274

```
class Recommendation(BaseModel)
```

Defines the data fields for a research-report recommendation.

#### `Recommendation._agentic_lenient` — method · line 284

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and validation information and applies _agentic_lenient_value before Recommendation validates the field.

### `ReportSections` — class · line 288

```
class ReportSections(BaseModel)
```

Defines the research report's grouped section data, including company-profile topics and recommendations.

#### `ReportSections._agentic_lenient` — method · line 307

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and validation information and applies _agentic_lenient_value before ReportSections validates the field.

### `ResearchReportSummary` — class · line 311

```
class ResearchReportSummary(BaseModel)
```

Defines the summary response schema for a research report.

#### `ResearchReportSummary._agentic_lenient` — method · line 324

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and validation information and applies _agentic_lenient_value before ResearchReportSummary validates the field.

### `ResearchReportResponse` — class · line 328

```
class ResearchReportResponse(BaseModel)
```

Defines the detailed response schema for a research report.

#### `ResearchReportResponse._agentic_lenient` — method · line 352

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and validation information and applies _agentic_lenient_value before ResearchReportResponse validates the field.

### `ResearchReportListResponse` — class · line 356

```
class ResearchReportListResponse(BaseModel)
```

Defines a response schema for a list of research reports.

#### `ResearchReportListResponse._agentic_lenient` — method · line 364

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and validation information and applies _agentic_lenient_value before ResearchReportListResponse validates the field.

### `ReportStats` — class · line 368

```
class ReportStats(BaseModel)
```

Defines the response schema for research-report statistics.

#### `ReportStats._agentic_lenient` — method · line 378

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and validation information and applies _agentic_lenient_value before ReportStats validates the field.

### `ErrorDetail` — class · line 382

```
class ErrorDetail(BaseModel)
```

Schema for individual error detail.

### `Error` — class · line 389

```
class Error(BaseModel)
```

Schema for error response.

# Dependencies

Libraries: `pydantic`, `datetime`, `typing`

# Related

- [Architecture overview](/architecture.md)
