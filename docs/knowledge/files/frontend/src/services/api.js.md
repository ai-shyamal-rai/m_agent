---
type: Source File
title: frontend/src/services/api.js
description: Defines frontend API methods for health checks, prospect drafts, research reports, report generation, review status, and activity.
resource: frontend/src/services/api.js
tags:
- javascript
- api-client
role: API client
language: javascript
lines: 87
symbols: 3
source_sha256: 21b4646b911ab4eccb5edb974f1325ea3144b038980df1ebf5363c419a03d263
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Defines frontend API methods for health checks, prospect drafts, research reports, report generation, review status, and activity.

# Functions and classes

### `request` — function · line 3

```
async function request(path, options = {})
```

Takes an API path and fetch options, requests the path under /api, parses a 204 response as null or parses the body according to its content type, throws an error for unsuccessful responses, and otherwise returns the body.

### `jsonRequest` — function · line 34

```
function jsonRequest(method, data)
```

Takes an HTTP method and data and returns fetch options containing that method and a JSON-stringified request body.

### `withQuery` — function · line 38

```
function withQuery(path, values)
```

Takes a path and values and returns the path with a query string containing values other than undefined, null, or the empty string.

# Related

- [Architecture overview](/architecture.md)
