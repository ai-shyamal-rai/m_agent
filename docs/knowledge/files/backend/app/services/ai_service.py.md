---
type: Source File
title: backend/app/services/ai_service.py
description: Builds research-report prompts and obtains structured report sections from AWS Bedrock.
resource: backend/app/services/ai_service.py
tags:
- python
- business-logic-service
role: Business logic (service)
language: python
lines: 238
symbols: 5
source_sha256: 05c2f025a4d944647f5f1f0b41310c3ab1ad350f3d1e13db360eba1a59954f00
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Builds research-report prompts and obtains structured report sections from AWS Bedrock.

# Functions and classes

### `get_bedrock_client` — function · line 14

```
def get_bedrock_client()
```

Takes no arguments and returns an AWS Bedrock Runtime client configured for the region from secrets configuration.

### `generate_report_sections` — function · line 20

```
def generate_report_sections(company_name: str | None, company_website: str | None, industry_domain: str | None, operating_regions: str | None, contact_person: str | None, known_business_requirements: str | None, research_instructions: str | None, research_depth: str) -> dict[str, Any]
```

Takes prospect details and research_depth, calls the configured AWS Bedrock model, and returns parsed report sections; it raises an HTTP 503 error when the model is not configured or the service call fails.

### `_build_report_prompt` — function · line 107

```
def _build_report_prompt(company_name: str | None, company_website: str | None, industry_domain: str | None, operating_regions: str | None, contact_person: str | None, known_business_requirements: str | None, research_instructions: str | None, research_depth: str) -> str
```

Takes the prospect details and research_depth and returns a prompt requesting a structured, unverified research report as JSON.

### `_parse_json_response` — function · line 201

```
def _parse_json_response(text: str) -> dict[str, Any]
```

Takes the model's text response and returns the parsed JSON report sections.

### `_get_empty_sections` — function · line 221

```
def _get_empty_sections() -> dict[str, Any]
```

Takes no arguments and returns an empty report-sections structure.

# Dependencies

Project files this file uses:

- [backend/secretsmanager.py](/files/backend/secretsmanager.py.md)

Libraries: `json`, `logging`, `typing`, `boto3`, `botocore.exceptions`, `fastapi`

# Related

- [Architecture overview](/architecture.md)
