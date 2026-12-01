import csv
from importlib.metadata import version as package_version
from pathlib import Path

import typer

from pyondb.drivers import BaseDriver
from pyondb.drivers import get_driver
from pyondb.utils import merge_n_db
from pyondb.utils import migrate
from pyondb.utils import print_db_as_table
from pyondb.utils import purge_db

app = typer.Typer(
    add_completion=False,
    context_settings={'help_option_names': ['-h', '--help']},
)


@app.callback(invoke_without_command=True)
def _configure(
    ctx: typer.Context,
    engine: str = typer.Option('json', help='JSON engine: json, ujson, or orjson'),
    info: bool = typer.Option(False, '--info', help='Get the pyondb version info and the JSON parser info'),
) -> None:
    try:
        driver = get_driver(engine)
    except (ImportError, ValueError) as exc:
        typer.echo(str(exc), err=True)
        raise typer.Exit(code=2)
    ctx.ensure_object(dict)
    ctx.obj['driver'] = driver
    if info:
        typer.echo(f'PyONDB - {package_version("pyondb")}')
        typer.echo(f"using '{driver.name}' JSON parser")
        raise typer.Exit()


@app.command('migrate', help='convert a v1 DB to v2')
def _migrate(
    ctx: typer.Context,
    old: Path = typer.Argument(..., exists=True, readable=True, help='the path to the db with the old schema'),
    new: Path = typer.Argument(..., help='the path to the file to put the db with the new schema'),
    indent: int = typer.Option(0, help='pretty-print the output DB with N spaces (orjson uses 2)'),
) -> None:
    driver: BaseDriver = ctx.obj['driver']
    with open(old, mode='rb') as f:
        new_data = migrate(driver.loads(f.read()))
    new.write_bytes(driver.dumps(new_data, indent))


@app.command('show', help='Pretty print a DB')
def _show(
    ctx: typer.Context,
    db: Path = typer.Argument(..., exists=True, readable=True, help='the path to the db to print as a table'),
) -> None:
    driver: BaseDriver = ctx.obj['driver']
    with open(db, mode='rb') as f:
        content, code = print_db_as_table(driver.loads(f.read()))
    typer.echo(content)
    raise typer.Exit(code=code)


@app.command('merge', help='merge two or more DB with the same keys')
def _merge(
    ctx: typer.Context,
    filenames: list[Path] | None = typer.Argument(None, exists=True, readable=True),
    output: Path = typer.Option(..., '--output', '-o', help='The name of the output JSON file.'),
) -> None:
    driver: BaseDriver = ctx.obj['driver']
    dbs_data = []
    for filename in filenames or []:
        with open(filename, mode='rb') as f:
            dbs_data.append(driver.loads(f.read()))
    new_db, op_string, err_code = merge_n_db(*dbs_data)
    if op_string and err_code:
        typer.echo(op_string, err=True)
        raise typer.Exit(code=err_code)
    output.write_bytes(driver.dumps(new_db))
    typer.echo("DB's merged successfully")


@app.command('tocsv', help='convert the DB to a csv file')
def _tocsv(
    ctx: typer.Context,
    db_file: Path = typer.Argument(..., exists=True, readable=True, help='The DB file to convert to CSV'),
    output: Path = typer.Option(..., '--output', '-o', help='The name of the output csv file'),
) -> None:
    driver: BaseDriver = ctx.obj['driver']
    with open(db_file, mode='rb') as f:
        with open(output, 'w', encoding='utf-8') as o:
            csv_write = csv.writer(o)
            db_data = driver.loads(f.read())
            if isinstance(db_data['keys'], list):
                keys = ['id'] + sorted(db_data['keys'])
                csv_write.writerow(keys)
                if isinstance(db_data['data'], dict):
                    for k, v in db_data['data'].items():
                        csv_write.writerow([k, *[v[i] for i in keys[1:]]])


@app.command('purge', help='purge / empty the whole DB')
def _purge(
    ctx: typer.Context,
    db_file: Path = typer.Argument(..., help='The DB file to purge'),
) -> None:
    driver: BaseDriver = ctx.obj['driver']
    db_file.write_bytes(driver.dumps(purge_db({})))


def main() -> None:
    app()


if __name__ == '__main__':
    main()
