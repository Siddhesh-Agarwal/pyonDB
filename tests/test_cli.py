import json
from importlib.metadata import version

import pytest

from pyondb.cli import main

PACKAGE_VERSION = version('pyondb')

OLD_DATA = {'data': [{'id': 1, 'name': 'a'}]}
MIGRATED_DATA = {'version': 2, 'keys': ['name'], 'data': {'1': {'name': 'a'}}}


def test_cli_info(capsys):
    assert main(('--info',)) == 0
    out, _ = capsys.readouterr()
    assert out == f"PyONDB - {PACKAGE_VERSION}\nusing 'json' JSON parser\n"


@pytest.mark.parametrize('engine', ['ujson', 'orjson'])
def test_cli_info_optional_engine(engine, capsys):
    pytest.importorskip(engine)

    assert main(('--engine', engine, '--info')) == 0
    out, _ = capsys.readouterr()
    assert out.endswith(f"using '{engine}' JSON parser\n")


def test_cli_unknown_engine(capsys):
    assert main(('--engine', 'sqlite', '--info')) == 2
    _, err = capsys.readouterr()
    assert 'unknown engine' in err


def test_cli_missing_optional_engine(monkeypatch, capsys):
    def raise_import(engine):
        raise ImportError("install 'pyondb[ujson]'")

    monkeypatch.setattr('pyondb.cli.get_driver', raise_import)

    assert main(('--engine', 'ujson', '--info')) == 2
    _, err = capsys.readouterr()
    assert "install 'pyondb[ujson]'" in err


def test_cli_migrate_compact(tmpdir):
    old = tmpdir.join('old.json')
    new = tmpdir.join('new.json')
    old.write(json.dumps(OLD_DATA))

    assert main(('migrate', old.strpath, new.strpath)) == 0
    assert new.read() == json.dumps(MIGRATED_DATA, separators=(',', ':'), ensure_ascii=False)


def test_cli_migrate_indent(tmpdir):
    old = tmpdir.join('old.json')
    new = tmpdir.join('new.json')
    old.write(json.dumps(OLD_DATA))

    assert main(('migrate', old.strpath, new.strpath, '--indent', '2')) == 0
    assert new.read() == json.dumps(MIGRATED_DATA, indent=2, ensure_ascii=False)


def test_cli_migrate_indent_four(tmpdir):
    old = tmpdir.join('old.json')
    new = tmpdir.join('new.json')
    old.write(json.dumps(OLD_DATA))

    assert main(('migrate', old.strpath, new.strpath, '--indent', '4')) == 0
    assert new.read() == json.dumps(MIGRATED_DATA, indent=4, ensure_ascii=False)
