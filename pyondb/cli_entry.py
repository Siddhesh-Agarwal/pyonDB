import sys


def main() -> None:
    try:
        from pyondb.cli import main as cli_main
    except ModuleNotFoundError as exc:
        if exc.name == 'typer':
            print(
                "The PyONDB CLI requires the optional 'cli' extra: pip install 'pyondb[cli]'",
                file=sys.stderr,
            )
            raise SystemExit(2) from None
        raise
    cli_main()
