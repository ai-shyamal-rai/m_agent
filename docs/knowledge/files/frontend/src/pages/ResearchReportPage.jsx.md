---
type: Source File
title: frontend/src/pages/ResearchReportPage.jsx
description: Displays a research report, its prospect details and analysis sections, and controls for editing, generating, reviewing, and deleting it.
resource: frontend/src/pages/ResearchReportPage.jsx
tags:
- javascript
- page-screen
role: Page (screen)
language: javascript
lines: 323
symbols: 17
source_sha256: bf59b5dd150a0385c09f2c5eaed100ca8c0dd8a94c0262a08f9ed2f67ec162f1
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Displays a research report, its prospect details and analysis sections, and controls for editing, generating, reviewing, and deleting it.

# Functions and classes

### `formatDate` — function · line 28

```
function formatDate(value)
```

Takes a date value and returns a medium-format date and time, or an em dash when the value is missing or invalid.

### `DetailValue` — React component · line 36

```
function DetailValue({ label, value, testId })
```

Takes label, value, and testId props and renders a labeled detail item, displaying an em dash for an empty value.

### `valueColumn` — function · line 40

```
const valueColumn = (key, label) =>
```

Takes a key and label and returns a column descriptor containing those values.

### `ResearchReportPage` — React component · line 43

```
export default function ResearchReportPage()
```

Reads reportId from the route, loads the research report through the API, and renders its details, analysis sections, tabs, and available actions.

### `handleRetryLoad` — function · line 79

```
const handleRetryLoad = () =>
```

Takes no arguments and increments the load attempt so the page requests the report again.

### `handleOpenEditor` — function · line 80

```
const handleOpenEditor = () =>
```

Takes no arguments, clears the action error, and opens the prospect editor dialog.

### `handleCloseEditor` — function · line 84

```
const handleCloseEditor = () =>
```

Takes no arguments and closes the prospect editor dialog.

### `handleBackToReports` — function · line 85

```
const handleBackToReports = () =>
```

Takes no arguments and navigates to /reports.

### `handleSaveChanges` — function · line 87

```
const handleSaveChanges = async (values) =>
```

Takes edited values, updates the report through the API, stores the returned report, and closes the editor; on failure it records an error and rethrows the error.

### `handleGenerate` — function · line 103

```
const handleGenerate = async () =>
```

Takes no arguments, requests report generation, and stores the returned report; on failure it records an action error.

### `handleDelete` — function · line 117

```
const handleDelete = async () =>
```

Takes no arguments, asks for confirmation, and deletes the report through the API before navigating to /reports; on failure it records an action error.

### `handleReviewStatus` — function · line 129

```
const handleReviewStatus = async (review_status) =>
```

Takes a review_status value, updates the report's review status through the API, and stores the returned report; on failure it records an action error.

### `handleTabChange` — function · line 140

```
const handleTabChange = (tab) =>
```

Takes a tab value and makes it the active report tab.

### `handleCorrectConflict` — function · line 141

```
const handleCorrectConflict = () =>
```

Takes no arguments and opens the prospect editor to correct a detected conflict.

### `handleCloseAccess` — function · line 142

```
const handleCloseAccess = () =>
```

Takes no arguments and closes the access-limit dialog.

### `list` — function · line 145

```
const list = (key) =>
```

Takes a report section key and returns its value when it is an array, or an empty array otherwise.

### `renderTable` — function · line 146

```
const renderTable = (title, rows, columns, testId, actionLabel, reviewStatus) =>
```

Takes a title, rows, columns, testId, actionLabel, and optional reviewStatus, and renders a SectionTable whose action updates the supplied review status when present.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)
- [frontend/src/components/AccessLimitDialog.jsx](/files/frontend/src/components/AccessLimitDialog.jsx.md)
- [frontend/src/components/ConflictCallout.jsx](/files/frontend/src/components/ConflictCallout.jsx.md)
- [frontend/src/components/EditProspectDialog.jsx](/files/frontend/src/components/EditProspectDialog.jsx.md)
- [frontend/src/components/ErrorState.jsx](/files/frontend/src/components/ErrorState.jsx.md)
- [frontend/src/components/LoadingSpinner.jsx](/files/frontend/src/components/LoadingSpinner.jsx.md)
- [frontend/src/components/ResearchReportTabs.jsx](/files/frontend/src/components/ResearchReportTabs.jsx.md)
- [frontend/src/components/SectionTable.jsx](/files/frontend/src/components/SectionTable.jsx.md)

Libraries: `react`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
