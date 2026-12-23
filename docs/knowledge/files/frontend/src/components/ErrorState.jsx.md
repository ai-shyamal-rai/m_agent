---
type: Source File
title: frontend/src/components/ErrorState.jsx
description: Displays an error message with an optional retry button.
resource: frontend/src/components/ErrorState.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 41
symbols: 2
source_sha256: 066df0cdd48199c04919bf1de855fed117fe4de8add63789b2893154917427a3
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Displays an error message with an optional retry button.

# Functions and classes

### `ErrorState` — React component · line 1

```
export default function ErrorState({ message = "Something went wrong. Try again.", onRetry, retryLabel = "Retry", })
```

Given message, onRetry, and retryLabel, renders the error message and shows a retry button only when onRetry is a function.

### `handleRetry` — function · line 6

```
const handleRetry = () =>
```

Takes no arguments and calls onRetry when it is a function; otherwise it does nothing.

# Related

- [Architecture overview](/architecture.md)
