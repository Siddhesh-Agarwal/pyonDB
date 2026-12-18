---
title: Engines
layout: default
nav_order: 4
---

# Engines

`PyonDB` accepts an `engine` argument. The default is `json` from the Python standard library.

```python
from pyondb import PyonDB

db = PyonDB('test.json')                   # standard-library json
db = PyonDB('test.json', engine='ujson')   # requires pyondb[ujson]
db = PyonDB('test.json', engine='orjson')  # requires pyondb[orjson]
```

## Available engines

| Engine | Extra | Notes |
| --- | --- | --- |
| `json` | none | Default. Always available. |
| `ujson` | `pyondb[ujson]` | Optional faster parser and serializer. |
| `orjson` | `pyondb[orjson]` | Optional fast parser and serializer. Pretty output supports only 2 spaces. |

Engine names are case-insensitive. Selecting an engine whose optional dependency is not installed raises an `ImportError` with the install command. An unknown engine raises `ValueError` listing the valid choices.

## Compact output and indentation

All engines write compact JSON by default. `PyonDB` has no `indent` option; use the CLI when you need pretty-printed output:

```bash
pyondb migrate old.json new.json --indent 2
```

`orjson` only supports 2-space pretty output, so other indent values are rounded by its serializer. The examples in these docs are pretty-printed for readability.

## The portable type subset

Every engine validates values before writing. This keeps a database readable by any engine, regardless of which one wrote it.

Supported values:

- `None`
- `bool`
- `int` in the 64-bit range
- finite `float`
- `str`
- `list` and `tuple` (tuples are written as JSON arrays)
- `dict` with string keys

Unsupported values such as `Decimal`, `datetime`, and `UUID` raise `TypeError`. Non-finite floats (`NaN`, `Infinity`, `-Infinity`) raise `ValueError`. Integers outside the 64-bit range raise `TypeError`.

> **Legacy files:** A file containing bare `NaN` or `Infinity` may load with the `json` or `ujson` engines, but not with `orjson`. Those values are not valid JSON and should not be written by new code.

## Cross-engine compatibility

A database written by one engine can be opened by another because all engines read and write the same schema and validate the same value types.

```python
from pyondb import PyonDB

writer = PyonDB('test.json', engine='orjson')
record_id = writer.add({'name': 'a', 'age': 1})

reader = PyonDB('test.json', engine='json')
assert reader.get_by_id(record_id) == {'name': 'a', 'age': 1}
```

UTF-8 text is written directly instead of being escaped as `\u` sequences.
