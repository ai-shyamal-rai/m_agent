---
type: Source File
title: frontend/src/pages/ProspectProfilePage.jsx
description: Displays the prospect profile form and report counts, allowing users to save a prospect draft or start research.
resource: frontend/src/pages/ProspectProfilePage.jsx
tags:
- javascript
- page-screen
role: Page (screen)
language: javascript
lines: 137
symbols: 4
source_sha256: 39fedc5061fe3ce6de7f6810cbca295451f35891eafc0d858dc3fdc5a8955288
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Displays the prospect profile form and report counts, allowing users to save a prospect draft or start research.

# Functions and classes

### `ProspectProfilePage` — React component · line 11

```
export default function ProspectProfilePage()
```

Loads report statistics through the API and renders the prospect form, report counts, and research guidance.

### `handleRetryStats` — function · line 39

```
const handleRetryStats = () =>
```

Takes no arguments and increments the statistics attempt so report counts are requested again.

### `handleSaveDraft` — function · line 41

```
const handleSaveDraft = async (values) =>
```

Takes prospect form values, creates a draft through the API, and navigates to its draft details when the response has an id; otherwise it throws an error.

### `handleStartResearch` — function · line 55

```
const handleStartResearch = async (values) =>
```

Takes prospect form values, creates a research report through the API, and navigates to it when the response has an id; otherwise it throws an error.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)
- [frontend/src/components/AlertCard.jsx](/files/frontend/src/components/AlertCard.jsx.md)
- [frontend/src/components/ErrorState.jsx](/files/frontend/src/components/ErrorState.jsx.md)
- [frontend/src/components/LoadingSpinner.jsx](/files/frontend/src/components/LoadingSpinner.jsx.md)
- [frontend/src/components/ProspectForm.jsx](/files/frontend/src/components/ProspectForm.jsx.md)

Libraries: `react`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
