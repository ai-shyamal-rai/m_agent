---
type: Source File
title: frontend/src/pages/DraftDetailsPage.jsx
description: Displays a prospect draft's details and conflict information, with controls to edit, generate a report from, or discard the draft.
resource: frontend/src/pages/DraftDetailsPage.jsx
tags:
- javascript
- page-screen
role: Page (screen)
language: javascript
lines: 189
symbols: 10
source_sha256: 1cea2323ad9182fae1e739cb69143de87095059c3d8b3f05c1faafb6e6b0c82f
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Displays a prospect draft's details and conflict information, with controls to edit, generate a report from, or discard the draft.

# Functions and classes

### `formatDate` — function · line 10

```
function formatDate(value)
```

Takes a date value and returns a medium-format date and time, or an em dash when the value is missing or invalid.

### `DetailValue` — React component · line 18

```
function DetailValue({ label, value, testId })
```

Takes label, value, and testId props and renders a labeled detail item, displaying an em dash for an empty value.

### `DraftDetailsPage` — React component · line 27

```
export default function DraftDetailsPage()
```

Reads draftId from the route, loads the prospect draft through the API, and renders its details, conflicts, and available actions.

### `handleRetryLoad` — function · line 58

```
const handleRetryLoad = () =>
```

Takes no arguments and increments the load attempt so the page requests the draft again.

### `handleOpenEditor` — function · line 59

```
const handleOpenEditor = () =>
```

Takes no arguments, clears the action error, and opens the prospect editor dialog.

### `handleCloseEditor` — function · line 63

```
const handleCloseEditor = () =>
```

Takes no arguments and closes the prospect editor dialog.

### `handleSaveChanges` — function · line 65

```
const handleSaveChanges = async (values) =>
```

Takes edited values, updates the draft through the API, stores the returned draft, and closes the editor; on failure it records an error and rethrows the error.

### `handleGenerate` — function · line 80

```
const handleGenerate = async () =>
```

Takes no arguments, generates a report from the draft through the API, and navigates to the report when the response has an id; otherwise it records an error.

### `handleDelete` — function · line 97

```
const handleDelete = async () =>
```

Takes no arguments, asks for confirmation, and deletes the draft through the API before navigating to /reports; on failure it records an error.

### `handleBackToReports` — function · line 108

```
const handleBackToReports = () =>
```

Takes no arguments and navigates to /reports.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)
- [frontend/src/components/ConflictCallout.jsx](/files/frontend/src/components/ConflictCallout.jsx.md)
- [frontend/src/components/DraftHistoryTimeline.jsx](/files/frontend/src/components/DraftHistoryTimeline.jsx.md)
- [frontend/src/components/EditProspectDialog.jsx](/files/frontend/src/components/EditProspectDialog.jsx.md)
- [frontend/src/components/ErrorState.jsx](/files/frontend/src/components/ErrorState.jsx.md)
- [frontend/src/components/LoadingSpinner.jsx](/files/frontend/src/components/LoadingSpinner.jsx.md)

Libraries: `react`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
