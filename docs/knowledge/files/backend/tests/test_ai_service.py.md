---
type: Source File
title: backend/tests/test_ai_service.py
description: 'Tests: `TestGenerateReportSections`, `TestParseJsonResponse`, `TestGetEmptySections`.'
resource: backend/tests/test_ai_service.py
tags:
- python
- tests
role: Tests
language: python
lines: 204
symbols: 14
source_sha256: 25365814af5223c08f8992ab0102d7ff075824fb36638d338ab29d2fdf87e3d0
generated:
  by: agentic-sdlc/knowledge-1
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Tests: `TestGenerateReportSections`, `TestParseJsonResponse`, `TestGetEmptySections`.

# Functions and classes

### `TestGenerateReportSections` — class · line 12

```
class TestGenerateReportSections
```

Tests for generate_report_sections function.

#### `TestGenerateReportSections.test_returns_503_when_model_id_not_configured` — method · line 15

```
def test_returns_503_when_model_id_not_configured(self)
```

Test that 503 is raised when BEDROCK_MODEL_ID is not configured.

#### `TestGenerateReportSections.test_returns_503_on_bedrock_client_error` — method · line 33

```
def test_returns_503_on_bedrock_client_error(self)
```

Test that 503 is raised when Bedrock returns a client error.

#### `TestGenerateReportSections.test_returns_parsed_sections_on_success` — method · line 60

```
def test_returns_parsed_sections_on_success(self)
```

Test that parsed sections are returned on successful Bedrock call.

#### `TestGenerateReportSections.test_strips_code_fences_from_response` — method · line 92

```
def test_strips_code_fences_from_response(self)
```

Test that code fences are stripped from Bedrock response.

### `TestParseJsonResponse` — class · line 124

```
class TestParseJsonResponse
```

Tests for _parse_json_response function.

#### `TestParseJsonResponse.test_parses_valid_json` — method · line 127

```
def test_parses_valid_json(self)
```

Test that valid JSON is parsed correctly.

#### `TestParseJsonResponse.test_strips_json_code_fence` — method · line 133

```
def test_strips_json_code_fence(self)
```

Test that ```json fences are stripped.

#### `TestParseJsonResponse.test_strips_plain_code_fence` — method · line 139

```
def test_strips_plain_code_fence(self)
```

Test that plain ``` fences are stripped.

#### `TestParseJsonResponse.test_returns_empty_sections_on_invalid_json` — method · line 145

```
def test_returns_empty_sections_on_invalid_json(self)
```

Test that empty sections are returned for invalid JSON.

### `TestGetEmptySections` — class · line 152

```
class TestGetEmptySections
```

Tests for _get_empty_sections function.

#### `TestGetEmptySections.test_returns_all_section_keys` — method · line 155

```
def test_returns_all_section_keys(self)
```

Test that all expected section keys are present.

#### `TestGetEmptySections.test_list_sections_are_empty_lists` — method · line 178

```
def test_list_sections_are_empty_lists(self)
```

Test that list sections are empty lists.

#### `TestGetEmptySections.test_final_assessment_is_none` — method · line 200

```
def test_final_assessment_is_none(self)
```

Test that final_assessment is None.

# Dependencies

Project files this file uses:

- [backend/app/services/ai_service.py](/files/backend/app/services/ai_service.py.md)

Libraries: `pytest`, `unittest.mock`, `fastapi`

# Related

- [Architecture overview](/architecture.md)
