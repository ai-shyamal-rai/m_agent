---
type: Source File
title: backend/app/database.py
description: Configures the SQLAlchemy engine, session factory, declarative model base, database session dependency, and PostgreSQL build schema.
resource: backend/app/database.py
tags:
- python
- database-connection
role: Database connection
language: python
lines: 104
symbols: 2
source_sha256: 6d667995b8a55f16693c613b41dc1903644230ab3dd37dc27e0f878aa47ad223
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Configures the SQLAlchemy engine, session factory, declarative model base, database session dependency, and PostgreSQL build schema.

# Functions and classes

### `_agentic_coerce_fk_ids` — function · line 39

```
def _agentic_coerce_fk_ids(session, _flush_context, _instances)
```

This SQLAlchemy before_flush listener takes a session and flush context, replaces ORM objects assigned to scalar foreign-key columns with their IDs when available, and returns nothing.

### `get_db` — function · line 69

```
def get_db()
```

Creates a database session, yields it to the caller, and closes it when the caller is finished.

# Dependencies

Project files this file uses:

- [backend/secretsmanager.py](/files/backend/secretsmanager.py.md)
- [backend/app/agentic_db_schema.py](/files/backend/app/agentic_db_schema.py.md)

Libraries: `os`, `sys`, `sqlalchemy`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
