---
type: Source File
title: frontend/src/pages/ResearchReportsPage.test.jsx
description: Tests the research reports list’s data and counts, loading and empty states, report navigation, and retry behavior after an error.
resource: frontend/src/pages/ResearchReportsPage.test.jsx
tags:
- javascript
- app-shell-and-routing
role: App shell and routing
language: javascript
lines: 133
symbols: 3
source_sha256: c857ac4215c5a53d6990b5e9ed75ff3efd22e251ede9216349e394d25be93074
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Tests the research reports list’s data and counts, loading and empty states, report navigation, and retry behavior after an error.

- Screens (routes): `/reports`, `/reports/:reportId`, `/`

# Functions and classes

### `jsonResponse` — function · line 10

```
function jsonResponse(body, status = 200)
```

Creates a response-like object from a body and optional status, defaulting to 200, with an ok flag and an asynchronous json method.

### `unexpectedRequest` — function · line 19

```
const unexpectedRequest = (url) =>
```

Creates an Error identifying a URL that the test did not expect to be requested.

### `renderReportsPage` — function · line 30

```
function renderReportsPage()
```

Renders ResearchReportsPage inside a MemoryRouter at /reports with routes for the report detail and prospect profile screens.

# Dependencies

Project files this file uses:

- [frontend/src/pages/ResearchReportsPage.jsx](/files/frontend/src/pages/ResearchReportsPage.jsx.md)

Libraries: `vitest`, `@testing-library/react`, `@testing-library/user-event`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
