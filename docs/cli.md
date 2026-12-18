---
title: CLI
layout: default
nav_order: 3
---

# CLI

The `pyondb` command is an optional extra:

```bash
pip install 'pyondb[cli]'
```

Without it, the command prints an install hint and exits with status 2. The CLI uses Typer; the base install stays free of Typer and its dependencies.

## Global options

```text
pyondb [OPTIONS] COMMAND [ARGS]...
```

| Option | Description |
| --- | --- |
| `--engine ENGINE` | JSON engine: `json` (default), `ujson`, or `orjson`. |
| `--info` | Print the PyONDB version and the active JSON parser, then exit. |
| `-h`, `--help` | Show help for the command or a subcommand. |

Put global options before the subcommand:

```bash
pyondb --engine orjson tocsv test.json -o test.csv
```

## Commands

### `pyondb migrate`

Convert a v1 database to the v2 schema.

```bash
pyondb migrate OLD NEW [--indent N]
```

| Argument | Description |
| --- | --- |
| `OLD` | Path to the v1 database file. |
| `NEW` | Path to write the v2 database file. |
| `--indent N` | Pretty-print the output with `N` spaces. The default is compact output. |

```bash
pyondb migrate old.json new.json --indent 2
```

`orjson` only supports 2-space pretty output.

### `pyondb merge`

Merge two or more databases that share the same keys.

```bash
pyondb merge FILE [FILE ...] --output OUTPUT
```

| Option | Description |
| --- | --- |
| `--output`, `-o` | Path to the merged JSON file. Required. |

```bash
pyondb merge january.json february.json -o first_quarter.json
```

All input files must have the same keys. If they do not, the command prints `All the DB's must have the same keys` to stderr and exits with status 1. With no input files, it writes an empty v2 database.

### `pyondb tocsv`

Convert a database to CSV.

```bash
pyondb tocsv DB --output OUTPUT
```

| Option | Description |
| --- | --- |
| `--output`, `-o` | Path to the output CSV file. Required. |

```bash
pyondb tocsv test.json -o test.csv
```

The first column is `id`, followed by the database keys in alphabetical order.

### `pyondb purge`

Empty a database file.

```bash
pyondb purge DB
```

```bash
pyondb purge test.json
```

## Viewing data

To view a database as a table, convert its records to CSV with [`jq`](https://jqlang.github.io/jq/) and open the result in [viewsv](https://github.com/Siddhesh-Agarwal/viewsv):

```bash
jq -r '.data | [.[]] | [first|keys_unsorted] + map([.[]]) | .[] | @csv' file > file.csv
viewsv file.csv
```

The `.data | [.[]] |` prefix selects the record objects from a PyONDB file. For a JSON array of records, use the same pipeline without that prefix:

```bash
jq -r '[first|keys_unsorted] + map([.[]]) | .[] | @csv' file
```

## Version info

```bash
pyondb --info
```

```text
PyONDB - 3.0.0
using 'json' JSON parser
```

Use `--engine` with `--info` to check an optional engine:

```bash
pyondb --engine orjson --info
```

## Exit codes

| Code | Meaning |
| --- | --- |
| `0` | Success. |
| `1` | Command failure, such as merging databases with different keys. |
| `2` | Usage or setup failure, such as an unknown or missing engine, a missing input path, or the CLI extra not being installed. |
