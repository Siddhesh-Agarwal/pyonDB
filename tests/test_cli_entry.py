import subprocess
import sys

FALLBACK_SCRIPT = """
import builtins

real_import = builtins.__import__


def fake_import(name, *args, **kwargs):
    if name == 'typer' or name.startswith('typer.'):
        raise ModuleNotFoundError("No module named 'typer'", name='typer')
    return real_import(name, *args, **kwargs)


builtins.__import__ = fake_import

from pyondb.cli_entry import main

main()
"""


def test_cli_entry_without_typer():
    result = subprocess.run([sys.executable, '-c', FALLBACK_SCRIPT], capture_output=True, text=True)

    assert result.returncode == 2
    assert result.stdout == ''
    assert result.stderr == "The PyONDB CLI requires the optional 'cli' extra: pip install 'pyondb[cli]'\n"
