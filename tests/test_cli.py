import json
from importlib.metadata import version

import orjson

from pysondb.cli import main

PACKAGE_VERSION = version('pysondb-v2')

OLD_DATA = {'data': [{'id': 1, 'name': 'a'}]}
MIGRATED_DATA = {'version': 2, 'keys': ['name'], 'data': {'1': {'name': 'a'}}}


def test_cli_info(capsys):
    assert main(('--info',)) == 0
    out, _ = capsys.readouterr()
    assert out == f"PysonDB - {PACKAGE_VERSION}\nusing 'orjson' JSON parser\n"


def test_cli_migrate_compact(tmpdir):
    old = tmpdir.join('old.json')
    new = tmpdir.join('new.json')
    old.write(json.dumps(OLD_DATA))

    assert main(('migrate', old.strpath, new.strpath)) == 0
    assert new.read() == orjson.dumps(MIGRATED_DATA).decode('utf-8')


def test_cli_migrate_indent(tmpdir):
    old = tmpdir.join('old.json')
    new = tmpdir.join('new.json')
    old.write(json.dumps(OLD_DATA))

    assert main(('migrate', old.strpath, new.strpath, '--indent', '2')) == 0
    assert new.read() == orjson.dumps(MIGRATED_DATA, option=orjson.OPT_INDENT_2).decode('utf-8')
