---
type: Source File
title: frontend/src/App.jsx
description: Defines the application shell and routes for prospect profiles, research reports, drafts, and unavailable pages.
resource: frontend/src/App.jsx
tags:
- javascript
- app-shell-and-routing
role: App shell and routing
language: javascript
lines: 36
symbols: 2
source_sha256: 097eeec32ea35d38d26fb3ba93141c056c14c4fb2c9bf2385666b692efefb2ee
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Defines the application shell and routes for prospect profiles, research reports, drafts, and unavailable pages.

- Screens (routes): `reports`, `reports/:reportId`, `drafts/:draftId`, `*`

# Functions and classes

### `NotFoundPage` — React component · line 8

```
function NotFoundPage()
```

Renders a page-not-found message and directs the user to continue using the navigation.

### `App` — React component · line 23

```
export default function App()
```

Renders the Layout shell with routes for the prospect profile at the index, the research report list at /reports, a report at /reports/:reportId, a draft at /drafts/:draftId, and NotFoundPage for other paths.

# Dependencies

Project files this file uses:

- [frontend/src/components/Layout.jsx](/files/frontend/src/components/Layout.jsx.md)
- [frontend/src/pages/DraftDetailsPage.jsx](/files/frontend/src/pages/DraftDetailsPage.jsx.md)
- [frontend/src/pages/ProspectProfilePage.jsx](/files/frontend/src/pages/ProspectProfilePage.jsx.md)
- [frontend/src/pages/ResearchReportPage.jsx](/files/frontend/src/pages/ResearchReportPage.jsx.md)
- [frontend/src/pages/ResearchReportsPage.jsx](/files/frontend/src/pages/ResearchReportsPage.jsx.md)

Libraries: `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
