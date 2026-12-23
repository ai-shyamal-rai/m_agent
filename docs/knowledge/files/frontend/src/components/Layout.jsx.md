---
type: Source File
title: frontend/src/components/Layout.jsx
description: Renders the application shell and navigation, and provides a global search across screens, research reports, and prospect drafts.
resource: frontend/src/components/Layout.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 291
symbols: 6
source_sha256: 36127364ce5c356dd76b9ef84f27eb1ad571039b5c073733551732424c61eef4
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Renders the application shell and navigation, and provides a global search across screens, research reports, and prospect drafts.

# Functions and classes

### `searchableText` — function · line 5

```
function searchableText(value)
```

Takes a value and returns its string representation in locale-aware lowercase, treating null or undefined as an empty string.

### `Layout` — React component · line 9

```
export default function Layout()
```

Takes no props and renders the application navigation and page outlet with a global search that can find screens, reports, and drafts.

### `handleKeyDown` — function · line 31

```
const handleKeyDown = (event) =>
```

Takes a keyboard event and opens global search for Ctrl+K or Command+K, or closes it for Escape.

### `loadRecords` — function · line 48

```
const loadRecords = async () =>
```

Takes an abort signal and loads research reports and prospect drafts through the API, updating search results and loading or error state unless the search effect has been cleaned up.

### `openResult` — function · line 109

```
const openResult = (path) =>
```

Takes a navigation path, closes and clears global search, and navigates to that path.

### `handleBackdropClick` — function · line 114

```
const handleBackdropClick = (event) =>
```

Takes a click event and closes global search when the click target is the backdrop itself.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
