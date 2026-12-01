from importlib.metadata import version

from pysondb.cli import main

PACKAGE_VERSION = version('pysondb-v2')


def test_cli_info(capsys):
    assert main(('--info',)) == 0
    out, _ = capsys.readouterr()
    assert out == f"PysonDB - {PACKAGE_VERSION}\nusing 'orjson' JSON parser\n"
