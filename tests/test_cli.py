import json
from importlib.metadata import version

import pytest
from typer.testing import CliRunner

from pyondb.cli import app

runner = CliRunner()
PACKAGE_VERSION = version('pyondb')

OLD_DATA = {'data': [{'id': 1, 'name': 'a'}]}
MIGRATED_DATA = {'version': 2, 'keys': ['name'], 'data': {'1': {'name': 'a'}}}


def test_cli_short_help():
    result = runner.invoke(app, ['-h'])
    assert result.exit_code == 0
    assert 'Usage:' in result.stdout


def test_cli_subcommand_short_help():
    result = runner.invoke(app, ['migrate', '-h'])
    assert result.exit_code == 0
    assert 'Usage:' in result.stdout


def test_cli_help_lists_command_descriptions():
    result = runner.invoke(app, ['--help'])
    assert result.exit_code == 0
    for description in (
        'convert a v1 DB to v2',
        'merge two or more DB with the same keys',
        'convert the DB to a csv file',
        'purge / empty the whole DB',
    ):
        assert description in result.stdout


def test_cli_show_command_removed():
    result = runner.invoke(app, ['show', '-h'])
    assert result.exit_code == 2


def test_cli_missing_input_path():
    result = runner.invoke(app, ['migrate', 'does-not-exist.json', 'out.json'])
    assert result.exit_code == 2


def test_cli_info():
    result = runner.invoke(app, ['--info'])
    assert result.exit_code == 0
    assert result.stdout == f"PyONDB - {PACKAGE_VERSION}\nusing 'json' JSON parser\n"


@pytest.mark.parametrize('engine', ['ujson', 'orjson'])
def test_cli_info_optional_engine(engine):
    pytest.importorskip(engine)

    result = runner.invoke(app, ['--engine', engine, '--info'])
    assert result.exit_code == 0
    assert result.stdout.endswith(f"using '{engine}' JSON parser\n")


def test_cli_unknown_engine():
    result = runner.invoke(app, ['--engine', 'sqlite', '--info'])
    assert result.exit_code == 2
    assert 'unknown engine' in result.stderr


def test_cli_missing_optional_engine(monkeypatch):
    def raise_import(engine):
        raise ImportError("install 'pyondb[ujson]'")

    monkeypatch.setattr('pyondb.cli.get_driver', raise_import)

    result = runner.invoke(app, ['--engine', 'ujson', '--info'])
    assert result.exit_code == 2
    assert "install 'pyondb[ujson]'" in result.stderr


def test_cli_migrate_compact(tmpdir):
    old = tmpdir.join('old.json')
    new = tmpdir.join('new.json')
    old.write(json.dumps(OLD_DATA))

    result = runner.invoke(app, ['migrate', old.strpath, new.strpath])
    assert result.exit_code == 0
    assert new.read() == json.dumps(MIGRATED_DATA, separators=(',', ':'), ensure_ascii=False)


def test_cli_migrate_indent(tmpdir):
    old = tmpdir.join('old.json')
    new = tmpdir.join('new.json')
    old.write(json.dumps(OLD_DATA))

    result = runner.invoke(app, ['migrate', old.strpath, new.strpath, '--indent', '2'])
    assert result.exit_code == 0
    assert new.read() == json.dumps(MIGRATED_DATA, indent=2, ensure_ascii=False)


def test_cli_migrate_indent_four(tmpdir):
    old = tmpdir.join('old.json')
    new = tmpdir.join('new.json')
    old.write(json.dumps(OLD_DATA))

    result = runner.invoke(app, ['migrate', old.strpath, new.strpath, '--indent', '4'])
    assert result.exit_code == 0
    assert new.read() == json.dumps(MIGRATED_DATA, indent=4, ensure_ascii=False)
