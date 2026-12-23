---
type: Source File
title: frontend/src/pages/ResearchReportsPage.jsx
description: Displays research reports and report counts, with search, status filtering, and actions to open, retry, or delete reports.
resource: frontend/src/pages/ResearchReportsPage.jsx
tags:
- javascript
- page-screen
role: Page (screen)
language: javascript
lines: 151
symbols: 9
source_sha256: db9a6ee0d237622827f63473785ea4cfb4ec17d3bf6bbce1b3b58fb421736584
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Displays research reports and report counts, with search, status filtering, and actions to open, retry, or delete reports.

# Functions and classes

### `ResearchReportsPage` — React component · line 11

```
export default function ResearchReportsPage()
```

Loads research reports and report statistics through the API and renders their counts, search and status controls, and report list.

### `handleRetryLoad` — function · line 56

```
const handleRetryLoad = () =>
```

Takes no arguments and increments the load attempt so the page requests report data again.

### `handleOpenReport` — function · line 57

```
const handleOpenReport = (reportId) =>
```

Takes a reportId and navigates to /reports/{reportId}.

### `handleSearchChange` — function · line 58

```
const handleSearchChange = (value) =>
```

Takes a search value and stores it as the report search query.

### `handleStatusChange` — function · line 59

```
const handleStatusChange = (value) =>
```

Takes a status value and stores it as the report status filter.

### `handleDeleteReport` — function · line 61

```
const handleDeleteReport = async (reportId) =>
```

Takes a reportId, asks for confirmation, and deletes that report through the API; on success it removes the report from the displayed list and reloads page data, and on failure it records an action error.

### `handleRetryReport` — function · line 74

```
const handleRetryReport = async (reportId) =>
```

Takes a reportId, asks the API to generate that report, and navigates to it on success; on failure it records an action error and reloads page data.

### `handleNewAnalysis` — function · line 89

```
const handleNewAnalysis = () =>
```

Takes no arguments and navigates to /.

### `handleCloseAccess` — function · line 90

```
const handleCloseAccess = () =>
```

Takes no arguments and closes the access-limit dialog.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)
- [frontend/src/components/AccessLimitDialog.jsx](/files/frontend/src/components/AccessLimitDialog.jsx.md)
- [frontend/src/components/ReportsTable.jsx](/files/frontend/src/components/ReportsTable.jsx.md)
- [frontend/src/components/ErrorState.jsx](/files/frontend/src/components/ErrorState.jsx.md)
- [frontend/src/components/LoadingSpinner.jsx](/files/frontend/src/components/LoadingSpinner.jsx.md)

Libraries: `react`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
