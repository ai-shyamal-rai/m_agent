---
type: Source File
title: frontend/src/pages/DraftDetailsPage.test.jsx
description: Tests that DraftDetailsPage displays fetched draft details and activity and opens an edit form with the draft's current values.
resource: frontend/src/pages/DraftDetailsPage.test.jsx
tags:
- javascript
- app-shell-and-routing
role: App shell and routing
language: javascript
lines: 87
symbols: 1
source_sha256: 8c5a41d972df0a297f3e63dc7cc27f39312451c008cf6cbacb5cd11fdb4628b0
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Tests that DraftDetailsPage displays fetched draft details and activity and opens an edit form with the draft's current values.

- Screens (routes): `/drafts/:draftId`

# Functions and classes

### `jsonResponse` — function · line 7

```
function jsonResponse(body, status = 200)
```

Takes a response body and optional status and returns a mock JSON response object with an ok flag, status, JSON content-type header, and asynchronous json method.

# Dependencies

Project files this file uses:

- [frontend/src/pages/DraftDetailsPage.jsx](/files/frontend/src/pages/DraftDetailsPage.jsx.md)

Libraries: `vitest`, `@testing-library/react`, `@testing-library/user-event`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
