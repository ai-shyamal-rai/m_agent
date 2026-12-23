---
type: Source File
title: frontend/src/components/ConflictCallout.jsx
description: Displays supplied conflicting details in a warning callout and optionally offers a correction action.
resource: frontend/src/components/ConflictCallout.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 34
symbols: 2
source_sha256: 5ef9a69a8717dd5cc43a843cf44d4255637666150a77beaff0344e3bda67a4f0
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Displays supplied conflicting details in a warning callout and optionally offers a correction action.

# Functions and classes

### `ConflictCallout` — React component · line 1

```
export default function ConflictCallout({ conflicts = [], onCorrect })
```

Given conflicts and onCorrect, returns null when conflicts is not a nonempty array, or renders a warning listing each conflict's field and message with an optional correction button.

### `handleCorrect` — function · line 4

```
const handleCorrect = () =>
```

Takes no arguments and calls onCorrect when it is a function; otherwise it does nothing.

# Related

- [Architecture overview](/architecture.md)
