---
title: Overview
---

# PyONDB

PyONDB (Python Object Notation DataBase) stores Python dictionaries in a JSON file.

## Installation

Requires Python 3.10 or newer.

```bash
pip install pyondb
```

Optional extras:

```bash
pip install 'pyondb[cli]'           # typer-based CLI
pip install 'pyondb[ujson]'         # ujson engine
pip install 'pyondb[orjson]'        # orjson engine
pip install 'pyondb[prettytable]'   # table output for the CLI
pip install 'pyondb[all]'           # everything above
```

## Quick start

```python
from pyondb import PyonDB

db = PyonDB('people.json')
record_id = db.add({'name': 'adwaith', 'age': 4})

print(record_id)                                      # '231541323453553701'
print(db.get_by_id(record_id))                        # {'name': 'adwaith', 'age': 4}
print(db.get_by_query(lambda row: row['age'] < 10))   # {record_id: {...}}
```

The database is stored as a UTF-8 JSON file:

```json
{
  "version": 2,
  "keys": ["age", "name"],
  "data": {
    "231541323453553701": {
      "name": "adwaith",
      "age": 4
    }
  }
}
```

## Documentation

- [Usage](usage.md) — open a database, manage records, and handle errors.
- [CLI](cli.md) — migrate, inspect, merge, export, and purge from the terminal.
- [Engines](engines.md) — choose `json`, `ujson`, or `orjson`.

## Development

```bash
uv sync
uv run pytest
uv run ruff check .
uv run ruff format --check .
uv run ty check
```
