---
type: Source File
title: backend/app/main.py
description: Initializes the FastAPI application, prepares database tables, and serves health and frontend routes.
resource: backend/app/main.py
tags:
- python
- application-entry-point
role: Application entry point
language: python
lines: 989
symbols: 34
source_sha256: 6d86f580c4e279f9f101a40f3c40e5f2a9b465ab82e570c4d6c6e596816c4579
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-23T05:52:10Z'
status: stable
---

# Purpose

Initializes the FastAPI application, prepares database tables, and serves health and frontend routes.

# Functions and classes

### `_agentic_unify_metadata` — function · line 32

```
def _agentic_unify_metadata()
```

Scans loaded `app` modules and copies their SQLAlchemy tables into `Base.metadata` when they are not already registered.

### `_agentic_type_family` — function · line 59

```
def _agentic_type_family(_type)
```

Takes a SQLAlchemy column type and returns a normalized family name such as `uuid`, `integer`, or `text`.

### `_agentic_key_type_mismatches` — function · line 74

```
def _agentic_key_type_mismatches(_tables)
```

Takes a list of tables and returns descriptions of foreign-key columns whose type families differ from their referenced columns.

### `_agentic_drop_drifted_tables` — function · line 90

```
def _agentic_drop_drifted_tables(_log, _tables)
```

Takes a logger and tables, and in a PostgreSQL QA run drops existing tables whose primary-key or foreign-key column types differ from the models.

### `_agentic_create_each` — function · line 125

```
def _agentic_create_each(_log, _tables)
```

Takes a logger and tables, tries to create them together, and falls back to creating them individually while logging failures.

### `_agentic_create_tables_safely` — function · line 159

```
def _agentic_create_tables_safely()
```

Creates application database tables using the module’s guarded table-creation logic.

### `_ensure_additive_schema_updates` — function · line 199

```
def _ensure_additive_schema_updates()
```

Ensures additive database schema updates are applied during application startup.

### `_agentic_additive_schema_updates_unsafe` — function · line 209

```
def _agentic_additive_schema_updates_unsafe()
```

Applies additive schema updates using the module’s direct database-update logic.

### `lifespan` — function · line 256

```
async def lifespan(app: FastAPI)
```

Runs application startup and shutdown work for the FastAPI application, including database preparation.

### `health_check` — API endpoint · line 293

```
def health_check()
```

Handles the application health-check request and returns a health response.

### `_agentic_api_health` — API endpoint · line 304

```
async def _agentic_api_health()
```

Provides the API health-check response for the application.

### `_spa_media_type` — function · line 334

```
def _spa_media_type(path)
```

Takes a static file path and returns the media type used to serve it.

### `_spa_file_response` — function · line 338

```
def _spa_file_response(path)
```

Takes a static file path and returns an HTTP response for that file.

### `_spa_find_static_dir` — function · line 343

```
def _spa_find_static_dir() -> _SpaPath
```

Locates and returns the directory containing the frontend’s static files.

### `_agentic_spa_root` — API endpoint · line 365

```
async def _agentic_spa_root()
```

Handles the frontend root request and serves the SPA entry point when available.

### `_agentic_spa_fallback` — API endpoint · line 373

```
async def _agentic_spa_fallback(full_path: str)
```

Takes a frontend path and serves the SPA fallback for routes that are not API routes.

### `_agentic_log_server_errors` — function · line 405

```
async def _agentic_log_server_errors(request, exc)
```

Configures server-error logging for the application.

### `_agentic_bootstrap_tables` — function · line 425

```
def _agentic_bootstrap_tables() -> None
```

Prepares database tables for the application’s startup bootstrap process.

### `_agentic_fill_label` — function · line 517

```
def _agentic_fill_label(_text)
```

Produces a label value for the database-fill process from the supplied input.

### `_agentic_fill_entity` — function · line 521

```
def _agentic_fill_entity(_table_name)
```

Produces an entity value for the database-fill process from the supplied input.

### `_agentic_fill_hint` — function · line 533

```
def _agentic_fill_hint(_table_name, _column_name)
```

Produces a hint value for the database-fill process from the supplied input.

### `_agentic_fill_check_sql` — function · line 544

```
def _agentic_fill_check_sql(_table, _column)
```

Builds or checks SQL used by the database-fill process for a supplied value or column.

### `_agentic_fill_check_values` — function · line 561

```
def _agentic_fill_check_values(_table, _column)
```

Checks candidate values used by the database-fill process.

### `_agentic_fill_check_bounds` — function · line 575

```
def _agentic_fill_check_bounds(_table, _column)
```

Checks bounds used by the database-fill process for a supplied value or column.

### `_agentic_fill_number` — function · line 600

```
def _agentic_fill_number(_type, _name, _index, _hint)
```

Produces a numeric value for the database-fill process from the supplied input.

### `_agentic_fill_text` — function · line 626

```
def _agentic_fill_text(_table, _column, _index, _hint)
```

Produces a text value for the database-fill process from the supplied input.

### `_agentic_fill_value` — function · line 672

```
def _agentic_fill_value(_table, _column, _index, _lookup)
```

Selects or produces a fill value for the supplied database input.

### `_agentic_fill_auto_pk` — function · line 746

```
def _agentic_fill_auto_pk(_table)
```

Produces a primary-key value for the database-fill process when one must be supplied.

### `_agentic_fill_rejected_columns` — function · line 755

```
def _agentic_fill_rejected_columns(_table, _message)
```

Identifies columns rejected by the database-fill process.

### `_agentic_fill_next_id` — function · line 775

```
def _agentic_fill_next_id(_column)
```

Finds the next identifier to use in the database-fill process.

### `_agentic_fill_vary` — function · line 782

```
def _agentic_fill_vary(_table, _column, _value, _index, _attempt, _lookup)
```

Produces a varied value from the supplied database-fill input.

### `_agentic_fill_repair` — function · line 813

```
def _agentic_fill_repair(_table, _auto, _row, _index, _attempt, _exc, _lookup)
```

Repairs a database-fill record using the supplied input.

### `_agentic_fill_insert` — function · line 840

```
def _agentic_fill_insert(_table, _auto, _rows, _lookup)
```

Inserts a record produced by the database-fill process.

### `_agentic_fill_empty_tables` — function · line 868

```
def _agentic_fill_empty_tables()
```

Fills empty database tables using the module’s database-fill process.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/routers/__init__.py](/files/backend/app/routers/__init__.py.md)
- [backend/app/seed.py](/files/backend/app/seed.py.md)

Libraries: `os`, `sys`, `sqlalchemy`, `contextlib`, `logging`, `fastapi`, `fastapi.middleware.cors`, `mimetypes`, `pathlib`, `fastapi.responses`, `traceback`, `fastapi.exception_handlers`

# Related

- [Architecture overview](/architecture.md)
