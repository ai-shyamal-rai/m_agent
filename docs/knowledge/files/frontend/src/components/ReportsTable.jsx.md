---
type: Source File
title: frontend/src/components/ReportsTable.jsx
description: Displays, filters, and paginates research reports, with controls for opening, retrying, and deleting them.
resource: frontend/src/components/ReportsTable.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 189
symbols: 11
source_sha256: 07ae882bf931a8398860e9946d51147212b58b0eefd2d970c842f194734fc5f1
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Displays, filters, and paginates research reports, with controls for opening, retrying, and deleting them.

# Functions and classes

### `formatDate` — function · line 8

```
function formatDate(value)
```

Takes a date value and returns it formatted with the medium date style, or an em dash if it is missing or invalid.

### `statusLabel` — function · line 16

```
function statusLabel(status)
```

Takes a report status and returns its display label, or “Unknown” for an unrecognized status.

### `statusTone` — function · line 25

```
function statusTone(status)
```

Takes a report status and returns the corresponding badge tone class, or the neutral tone for an unrecognized status.

### `ReportsTable` — React component · line 34

```
export default function ReportsTable({ reports = [], total, loading = false, error = "", onRetryLoad, onOpen, onRetry, onDelete, onSearchChange,…)
```

Takes report data, loading and error state, and optional callbacks, then renders search and status filters, a report table or relevant empty/loading/error state, and pagination controls.

### `handleSearchChange` — function · line 67

```
const handleSearchChange = (event) =>
```

Takes a search input event, updates the search text, resets the current page to 1, and calls onSearchChange with the new value when provided.

### `handleStatusChange` — function · line 74

```
const handleStatusChange = (event) =>
```

Takes a status filter event, updates the selected status, resets the current page to 1, and calls onStatusChange with the new value when provided.

### `handleOpen` — function · line 81

```
const handleOpen = (reportId) =>
```

Takes a report ID and calls onOpen with it when that callback is provided.

### `handleRetry` — function · line 85

```
const handleRetry = (reportId) =>
```

Takes a report ID and calls onRetry with it when that callback is provided.

### `handleDelete` — function · line 89

```
const handleDelete = (reportId) =>
```

Takes a report ID and calls onDelete with it when that callback is provided.

### `handlePreviousPage` — function · line 93

```
const handlePreviousPage = () =>
```

Takes no arguments and moves to the previous page without going below page 1.

### `handleNextPage` — function · line 94

```
const handleNextPage = () =>
```

Takes no arguments and moves to the next page without going past the calculated page count.

# Dependencies

Project files this file uses:

- [frontend/src/components/EmptyState.jsx](/files/frontend/src/components/EmptyState.jsx.md)
- [frontend/src/components/ErrorState.jsx](/files/frontend/src/components/ErrorState.jsx.md)
- [frontend/src/components/LoadingSpinner.jsx](/files/frontend/src/components/LoadingSpinner.jsx.md)

Libraries: `react`

# Related

- [Architecture overview](/architecture.md)
