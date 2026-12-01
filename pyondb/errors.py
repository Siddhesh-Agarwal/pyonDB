class PyonDBError(Exception):
    """Base class for all PyONDB errors."""

    def __init__(self, message: str) -> None:
        self.message = message

    def __str__(self) -> str:
        return str(self.message)


class UnknownKeyError(PyonDBError):
    pass


class SchemaTypeError(PyonDBError):
    pass


class IdDoesNotExistError(PyonDBError):
    pass
