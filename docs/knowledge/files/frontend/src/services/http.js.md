---
type: Source File
title: frontend/src/services/http.js
description: Provides the shared HTTP request helper for building API URLs, sending requests, parsing responses, and reporting errors.
resource: frontend/src/services/http.js
tags:
- javascript
- api-client
role: API client
language: javascript
lines: 101
symbols: 5
source_sha256: e2375ca5cd03edbeabc9b26e35687495370858f2c3e96af2c6b500c60865c160
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Provides the shared HTTP request helper for building API URLs, sending requests, parsing responses, and reporting errors.

# Functions and classes

### `toQuery` — function · line 9

```
function toQuery(params)
```

Takes optional query parameters and returns a query string, omitting null, undefined, and empty-string values and appending each array item separately.

### `withBase` — function · line 21

```
function withBase(path)
```

Takes a path and returns it unchanged if it is an absolute HTTP(S) URL or already starts with /api; otherwise, it prefixes /api.

### `messageFrom` — function · line 29

```
function messageFrom(data, status)
```

Takes response data and a status and returns a readable error message from detail, message, error, or validation entries, falling back to the status.

### `readBody` — function · line 46

```
async function readBody(response)
```

Takes a response and returns null for status 204 or an empty or unreadable body, otherwise parsing response text as JSON when possible or returning the text.

### `request` — function · line 67

```
export async function request(path, options = {})
```

Takes a path and optional method, parameters, body, headers, and signal; sends a fetch request to the resulting URL, parses the response, throws an error with status and data for failed responses, and otherwise returns the parsed data.

# Related

- [Architecture overview](/architecture.md)
