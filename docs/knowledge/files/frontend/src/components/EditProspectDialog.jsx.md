---
type: Source File
title: frontend/src/components/EditProspectDialog.jsx
description: Renders a dialog for editing prospect details and submitting the changes through a callback.
resource: frontend/src/components/EditProspectDialog.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 277
symbols: 7
source_sha256: 31bf3882f30b4aa6f2338f48f9880a28ff4f688c9f1813dcce99bbcafc771325
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Renders a dialog for editing prospect details and submitting the changes through a callback.

# Functions and classes

### `formValues` — function · line 14

```
function formValues(values)
```

Takes optional values and returns an object containing every form field, using its empty-form default when a value is missing.

### `validate` — function · line 20

```
function validate(values)
```

Takes prospect form values and returns field errors for a missing company name and website, an invalid website URL, or fields exceeding their length limits.

### `EditProspectDialog` — React component · line 48

```
export default function EditProspectDialog({ open = true, initialValues, onClose, onSave, saving = false, error = "", })
```

Takes dialog visibility, initial prospect values, save and close callbacks, and save status or error props, then renders an editable prospect form when open.

### `handleKeyDown` — function · line 70

```
const handleKeyDown = (event) =>
```

Takes a keyboard event and calls onClose when the dialog is open and the event key is Escape.

### `handleChange` — function · line 77

```
const handleChange = (e) =>
```

Takes a form input event, updates the matching form value, clears that field’s validation error, and clears the local save error.

### `handleClose` — function · line 90

```
const handleClose = () =>
```

Takes no arguments and calls onClose when that callback is provided.

### `handleSubmit` — function · line 94

```
const handleSubmit = async (event) =>
```

Takes a form submit event, prevents the browser submission, validates the form, and calls onSave with a copy of the form values when valid, displaying an error if saving fails or no callback is provided.

# Dependencies

Libraries: `react`

# Related

- [Architecture overview](/architecture.md)
