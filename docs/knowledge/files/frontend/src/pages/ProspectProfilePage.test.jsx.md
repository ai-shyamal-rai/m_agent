---
type: Source File
title: frontend/src/pages/ProspectProfilePage.test.jsx
description: Tests the Prospect Profile page’s report counts, intake fields, validation, report creation, and navigation behavior.
resource: frontend/src/pages/ProspectProfilePage.test.jsx
tags:
- javascript
- app-shell-and-routing
role: App shell and routing
language: javascript
lines: 147
symbols: 4
source_sha256: 46d031bf17f1d5eb94644c0f8124b338361a10eff0068c077176e4d2423e69e0
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Tests the Prospect Profile page’s report counts, intake fields, validation, report creation, and navigation behavior.

- Screens (routes): `/`, `/reports/:reportId`, `/drafts/:draftId`

# Functions and classes

### `jsonResponse` — function · line 12

```
function jsonResponse(body, status)
```

Creates a response-like object from a body and optional status, with an ok flag and an asynchronous json method.

### `unexpected` — function · line 22

```
const unexpected = (url) =>
```

Creates an Error identifying a URL that the test did not expect to be requested.

### `renderPage` — function · line 24

```
function renderPage()
```

Renders ProspectProfilePage inside a MemoryRouter with routes for the profile, report, and draft screens.

### `isCreate` — function · line 36

```
function isCreate(url, options)
```

Checks whether a URL and request options identify a POST request to /api/research-reports and returns a boolean.

# Dependencies

Project files this file uses:

- [frontend/src/pages/ProspectProfilePage.jsx](/files/frontend/src/pages/ProspectProfilePage.jsx.md)

Libraries: `vitest`, `@testing-library/react`, `@testing-library/user-event`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
