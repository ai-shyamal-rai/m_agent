---
type: Source File
title: frontend/src/pages/ResearchReportPage.test.jsx
description: Tests loading and displaying a research report, navigating report tabs, updating review status, and recovering from load errors.
resource: frontend/src/pages/ResearchReportPage.test.jsx
tags:
- javascript
- app-shell-and-routing
role: App shell and routing
language: javascript
lines: 175
symbols: 3
source_sha256: f4abbc3528166a5996b45ed248f1a7b3e413f0d291963cfeebe09ec28067bb6d
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Tests loading and displaying a research report, navigating report tabs, updating review status, and recovering from load errors.

- Screens (routes): `/reports/:reportId`, `/reports`

# Functions and classes

### `jsonResponse` — function · line 7

```
function jsonResponse(body, status = 200)
```

Creates a response-like object from a body and optional status, defaulting to 200, with an ok flag and an asynchronous json method.

### `unexpectedRequest` — function · line 18

```
const unexpectedRequest = (url) =>
```

Creates an Error identifying a URL that the test did not expect to be requested.

### `renderReportPage` — function · line 78

```
function renderReportPage()
```

Renders ResearchReportPage inside a MemoryRouter at /reports/41 with routes for the report and reports list.

# Dependencies

Project files this file uses:

- [frontend/src/pages/ResearchReportPage.jsx](/files/frontend/src/pages/ResearchReportPage.jsx.md)

Libraries: `vitest`, `@testing-library/react`, `@testing-library/user-event`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
