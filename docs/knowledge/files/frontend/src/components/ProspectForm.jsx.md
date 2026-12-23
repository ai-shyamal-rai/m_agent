---
type: Source File
title: frontend/src/components/ProspectForm.jsx
description: Renders a form for entering prospect details and saving a draft or starting research.
resource: frontend/src/components/ProspectForm.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 261
symbols: 7
source_sha256: 5f7010f652feba3c21366991d60db6cc159deff2d3872ee61fcbfd508f91fda8
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Renders a form for entering prospect details and saving a draft or starting research.

# Functions and classes

### `getFormValues` — function · line 14

```
function getFormValues(values)
```

Takes optional initial values and returns an object containing every prospect form field, using its empty-form default when a value is missing.

### `validate` — function · line 20

```
function validate(values)
```

Takes prospect form values and returns field errors for missing company name and website, an invalid website URL, fields exceeding their length limits, or an unsupported research depth.

### `ProspectForm` — React component · line 51

```
export default function ProspectForm({ initialValues, onSaveDraft, onStartResearch, saving = false, error = "", successMessage = "", })
```

Takes initial values, draft and research callbacks, and request status or message props, then renders prospect input fields and actions for saving a draft or starting research.

### `handleChange` — function · line 64

```
const handleChange = (e) =>
```

Takes a form input event, updates the matching form value, clears that field’s validation error, and clears the local request error.

### `submit` — function · line 77

```
const submit = async (action) =>
```

Takes an action string, validates the form, and calls the draft-save or research callback with a copy of the form values, recording an error if validation or callback availability prevents submission or the callback rejects.

### `handleSubmit` — function · line 99

```
const handleSubmit = async (event) =>
```

Takes a form submit event, prevents the browser submission, and submits the form using the research action.

### `handleSaveDraft` — function · line 104

```
const handleSaveDraft = async () =>
```

Takes no arguments and submits the form using the draft action.

# Dependencies

Libraries: `react`

# Related

- [Architecture overview](/architecture.md)
