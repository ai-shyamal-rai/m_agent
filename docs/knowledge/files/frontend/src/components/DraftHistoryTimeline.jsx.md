---
type: Source File
title: frontend/src/components/DraftHistoryTimeline.jsx
description: Loads and displays activity events for a prospect draft, with loading, empty, and retryable error states.
resource: frontend/src/components/DraftHistoryTimeline.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 94
symbols: 3
source_sha256: 2edef385fb9698d6ee84e9f227331ee5c22de75cd0e95e271894c3f9b65c0965
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Loads and displays activity events for a prospect draft, with loading, empty, and retryable error states.

# Functions and classes

### `formatDate` — function · line 4

```
function formatDate(value)
```

Takes a date value and returns it formatted with medium date and short time styles, or an em dash if it is missing or invalid.

### `DraftHistoryTimeline` — React component · line 15

```
export default function DraftHistoryTimeline({ draftId })
```

Takes a draft ID, loads its activity through the API, and renders the events as a timeline or a loading, empty, or error state.

### `handleRetry` — function · line 44

```
const handleRetry = () =>
```

Takes no arguments and increments the load attempt so the draft activity request runs again.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`

# Related

- [Architecture overview](/architecture.md)
