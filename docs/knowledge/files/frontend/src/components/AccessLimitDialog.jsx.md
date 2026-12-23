---
type: Source File
title: frontend/src/components/AccessLimitDialog.jsx
description: Displays a warning that the app does not enforce report access permissions.
resource: frontend/src/components/AccessLimitDialog.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 77
symbols: 3
source_sha256: beee4435a23e675b66bb1ae5b1363a6cee46386b8627293aade188f76aa1958a
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Displays a warning that the app does not enforce report access permissions.

# Functions and classes

### `AccessLimitDialog` — React component · line 3

```
export default function AccessLimitDialog({ open, onClose })
```

Takes an open flag and an optional close callback, then renders an access-limitation warning dialog when open or nothing when closed.

### `handleKeyDown` — function · line 7

```
const handleKeyDown = (event) =>
```

Takes a keyboard event and calls onClose when the dialog is open and the event key is Escape.

### `handleClose` — function · line 19

```
const handleClose = () =>
```

Takes no arguments and calls onClose when that callback is provided.

# Dependencies

Libraries: `react`

# Related

- [Architecture overview](/architecture.md)
