from importlib.metadata import version

from pysondb.cli import main

PACKAGE_VERSION = version('pysondb-v2')


def test_cli_info_ujson_exist(mocker, capsys):
    mocker.patch('pysondb.db.UJSON', True)

    assert main(('--info',)) == 0
    out, _ = capsys.readouterr()
    assert out == f"PysonDB - {PACKAGE_VERSION}\nusing 'ujson' JSON parser\n"


def test_cli_info_ujson_does_not_exist(mocker, capsys):
    mocker.patch('pysondb.db.UJSON', False)

    assert main(('--info',)) == 0
    out, _ = capsys.readouterr()
    assert out == f'PysonDB - {PACKAGE_VERSION}\nusing builtin JSON parser\n'
