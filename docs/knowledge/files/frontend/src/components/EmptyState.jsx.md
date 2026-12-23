---
type: Source File
title: frontend/src/components/EmptyState.jsx
description: Displays an empty-state message with an optional action button.
resource: frontend/src/components/EmptyState.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 26
symbols: 2
source_sha256: 9ed806e542b31aa424c7d792fd0545d4301645474d6a6b41572ffccc6d4a4ea4
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Displays an empty-state message with an optional action button.

# Functions and classes

### `EmptyState` — React component · line 1

```
export default function EmptyState({ message = "No items yet.", actionLabel, onAction, })
```

Given message, actionLabel, and onAction, renders the message and shows an action button only when actionLabel is truthy and onAction is a function.

### `handleAction` — function · line 6

```
const handleAction = () =>
```

Takes no arguments and calls onAction when it is a function; otherwise it does nothing.

# Related

- [Architecture overview](/architecture.md)
