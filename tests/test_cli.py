import json
from importlib.metadata import version

import pytest
from typer.testing import CliRunner

from pyondb.cli import app

runner = CliRunner()
PACKAGE_VERSION = version('pyondb')

OLD_DATA = {'data': [{'id': 1, 'name': 'a'}]}
MIGRATED_DATA = {'version': 2, 'keys': ['name'], 'data': {'1': {'name': 'a'}}}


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
