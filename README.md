## PyONDB

PyONDB (Python Object Notation DataBase) stores data in JSON files.

## Installation

```bash
pip install pyondb
pip install 'pyondb[cli]'      # optional CLI (typer)
pip install 'pyondb[ujson]'    # optional ujson engine
pip install 'pyondb[orjson]'   # optional orjson engine
pip install 'pyondb[all]'      # all optional engines and CLI
```

## Engines

`PyonDB` defaults to the standard-library `json` engine.

```python
from pyondb import PyonDB

db = PyonDB('test.json')                  # stdlib json
db = PyonDB('test.json', engine='ujson')  # requires pyondb[ujson]
db = PyonDB('test.json', engine='orjson') # requires pyondb[orjson]
```

Supported engines are `json`, `ujson`, and `orjson`. Selecting an engine whose
optional dependency is not installed raises an `ImportError` with the install
command.

All engines write compact JSON by default. `PyonDB` has no `indent` option; use
`pyondb migrate --indent N` when you need pretty-printed output. `orjson` only
supports 2-space pretty output.

The drivers enforce a portable subset so a database written by one engine can
be read by the others. Supported values are `None`, `bool`, `int`, `float`,
`str`, `list`, `tuple`, and `dict` with string keys. Other types such as
`Decimal`, `datetime`, and `UUID` are rejected.

Integers must fit in the 64-bit range. `NaN`, `Infinity`, and `-Infinity` are
rejected rather than written as `null`. UTF-8 is written directly instead of
being escaped as `\u` sequences. Legacy files containing bare `NaN`/`Infinity`
may load with the `json` or `ujson` engines but not with `orjson`; they are not
valid JSON. The examples below are pretty-printed for readability.

## CLI

The `pyondb` command requires the optional `cli` extra:

```bash
pip install 'pyondb[cli]'
```

```bash
pyondb --info
pyondb --engine orjson tocsv test.json -o test.csv
pyondb migrate old.json new.json --indent 2
```

Without the extra, the `pyondb` command prints an install hint and exits 2.

To view a database as a table, convert its records to CSV with `jq` and open them with [viewsv](https://github.com/Siddhesh-Agarwal/viewsv):

```bash
jq -r '.data | [.[]] | [first|keys_unsorted] + map([.[]]) | .[] | @csv' file | viewsv
```

## The new DB schema

```json

{
    "version": 2,
    "keys": ["a", "b", "c"],
    "data": {
        "384753047545745": {
            "a": 1,
            "b": "something",
            "c": true
        }
    }
}

```

## Quick walk through of all the methods

```python
from pyondb import PyonDB


db = PyonDB('test.json')
```

```python
!cat test.json
```

    {
        "version": 2,
        "keys": [],
        "data": {}
    }

### add

```python
id = db.add({
    'name': 'adwaith',
    'age': 4,
    'knows_python': True
})
print(id)
```

    231541323453553701

```python
!cat test.json
```

    {
        "version": 2,
        "keys": [
            "age",
            "knows_python",
            "name"
        ],
        "data": {
            "231541323453553701": {
                "name": "adwaith",
                "age": 4,
                "knows_python": true
            }
        }
    }

## add_many

```python
added_values = db.add_many([
    {
        'name': 'fredy',
        'age': 19,
        'knows_python': True
    },
    {
        'name': 'kenny',
        'age': 19,
        'knows_python': False
    }
])
print(added_values)
```

    None

```python
added_values = db.add_many([
    {
        'name': 'mathew',
        'age': 22,
        'knows_python': False
    },
    {
        'name': 'abi',
        'age': 19,
        'knows_python': True
    }
], json_response=True)
print(added_values)
```

    {'330993934764646664': {'name': 'mathew', 'age': 22, 'knows_python': False}, '131457970736078364': {'name': 'abi', 'age': 19, 'knows_python': True}}

```python
!cat test.json
```

    {
        "version": 2,
        "keys": [
            "age",
            "knows_python",
            "name"
        ],
        "data": {
            "231541323453553701": {
                "name": "adwaith",
                "age": 4,
                "knows_python": true
            },
            "263597723557497291": {
                "name": "fredy",
                "age": 19,
                "knows_python": true
            },
            "299482429835276227": {
                "name": "kenny",
                "age": 19,
                "knows_python": false
            },
            "330993934764646664": {
                "name": "mathew",
                "age": 22,
                "knows_python": false
            },
            "131457970736078364": {
                "name": "abi",
                "age": 19,
                "knows_python": true
            }
        }
    }

## get_by_id

```python
print(db.get_by_id('263597723557497291'))
```

    {'name': 'fredy', 'age': 19, 'knows_python': True}

## get_by_query

```python
def age_divisible_by_2(data):
    if data['age'] % 2 == 0:
        return True

print(db.get_by_query(query=age_divisible_by_2))
```

    {'231541323453553701': {'name': 'adwaith', 'age': 4, 'knows_python': True}, '330993934764646664': {'name': 'mathew', 'age': 22, 'knows_python': False}}

## get_all

```python
print(db.get_all())
```

    {'231541323453553701': {'name': 'adwaith', 'age': 4, 'knows_python': True}, '263597723557497291': {'name': 'fredy', 'age': 19, 'knows_python': True}, '299482429835276227': {'name': 'kenny', 'age': 19, 'knows_python': False}, '330993934764646664': {'name': 'mathew', 'age': 22, 'knows_python': False}, '131457970736078364': {'name': 'abi', 'age': 19, 'knows_python': True}}

## update_by_id

```python
updated_data = db.update_by_id('231541323453553701', {
    'age': 18
})
print(updated_data)
```

    {'name': 'adwaith', 'age': 18, 'knows_python': True}

## update_by_query

```python
updated_ids = db.update_by_query(
    query=lambda x: x['name'] == 'abi',
    new_data={'knows_python': False}
)
print(updated_ids)
```

    ['131457970736078364']

```python
!cat test.json
```

    {
        "version": 2,
        "keys": [
            "age",
            "knows_python",
            "name"
        ],
        "data": {
            "231541323453553701": {
                "name": "adwaith",
                "age": 18,
                "knows_python": true
            },
            "263597723557497291": {
                "name": "fredy",
                "age": 19,
                "knows_python": true
            },
            "299482429835276227": {
                "name": "kenny",
                "age": 19,
                "knows_python": false
            },
            "330993934764646664": {
                "name": "mathew",
                "age": 22,
                "knows_python": false
            },
            "131457970736078364": {
                "name": "abi",
                "age": 19,
                "knows_python": false
            }
        }
    }

## delete_by_id

```python
db.delete_by_id('131457970736078364')  # delete abi
```

```python
!cat test.json
```

    {
        "version": 2,
        "keys": [
            "age",
            "knows_python",
            "name"
        ],
        "data": {
            "231541323453553701": {
                "name": "adwaith",
                "age": 18,
                "knows_python": true
            },
            "263597723557497291": {
                "name": "fredy",
                "age": 19,
                "knows_python": true
            },
            "299482429835276227": {
                "name": "kenny",
                "age": 19,
                "knows_python": false
            },
            "330993934764646664": {
                "name": "mathew",
                "age": 22,
                "knows_python": false
            }
        }
    }

## delete_by_query

```python
ids = db.delete_by_query(lambda x: x['knows_python'] is False)
print(ids)
```

    ['299482429835276227', '330993934764646664']

```python
!cat test.json
```

    {
        "version": 2,
        "keys": [
            "age",
            "knows_python",
            "name"
        ],
        "data": {
            "231541323453553701": {
                "name": "adwaith",
                "age": 18,
                "knows_python": true
            },
            "263597723557497291": {
                "name": "fredy",
                "age": 19,
                "knows_python": true
            }
        }
    }

## purge

```python
db.purge()
```

```python
!cat test.json
```

    {
        "version": 2,
        "keys": [],
        "data": {}
    }

## Development

Requires Python 3.10 or newer.

```bash
uv sync
uv run pytest
uv run ruff check .
uv run ruff format .
uv run ty check
```

For more docs click [here](https://github.com/Siddhesh-Agarwal/pyondb/tree/main/docs)
