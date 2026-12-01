## PysonDB-V2

## JSON output

PysonDB uses [orjson](https://github.com/ijl/orjson). DB files are written as
compact JSON by default. Pass a positive `indent` to `PysonDB` or `--indent 2`
to `pysondb migrate` for 2-space pretty output. The examples below are
pretty-printed for readability.

orjson is stricter than the standard library in some ways:

- Non-string dict keys and integers outside the 64-bit range are rejected on
  write.
- PysonDB rejects `NaN`, `Infinity`, and `-Infinity` because orjson would
  otherwise silently serialize them as `null`.
- DB files written by older versions containing bare `NaN`/`Infinity` are not
  valid JSON and will fail to load; convert them before upgrading.
- Integers larger than the 64-bit range in legacy files may be read back as
  floats, losing precision.
- UTF-8 is written directly instead of being escaped as `\u` sequences.

## The new DB schema

```json

{
    "version": 2,
    "keys" ["a", "b", "c"],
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
from pysondb import PysonDB


db = PysonDB('test.json')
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

For more docs click [here](https://github.com/pysonDB/pysonDB-v2/tree/master/docs)
