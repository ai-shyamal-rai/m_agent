---
type: Source File
title: frontend/src/components/SectionTable.jsx
description: Renders a titled table of supplied rows and columns, with an optional action button and an empty-state message.
resource: frontend/src/components/SectionTable.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 69
symbols: 3
source_sha256: a07516635169d58e1d87ab604d34b69f4875f87fd9c8fc1ad98a5578a9663f21
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Renders a titled table of supplied rows and columns, with an optional action button and an empty-state message.

# Functions and classes

### `displayValue` — function · line 1

```
function displayValue(value)
```

Given a value, returns an em dash for null, undefined, or an empty string, and otherwise returns the value converted to a string.

### `SectionTable` — React component · line 6

```
export default function SectionTable({ title, columns = [], rows = [], emptyMessage = "No data yet.", actionLabel, onAction, testId = "section-table", })
```

Given a title, columns, rows, emptyMessage, actionLabel, onAction, and testId, renders a labeled card containing either an empty-state message or a table whose cells use each column's render function or the corresponding row value.

### `handleAction` — function · line 18

```
const handleAction = () =>
```

Takes no arguments and calls onAction when it is a function; otherwise it does nothing.

# Related

- [Architecture overview](/architecture.md)
