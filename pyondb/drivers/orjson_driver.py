from typing import Any

from pyondb.drivers.base import BaseDriver

_orjson: Any = None
try:
    import orjson

    _orjson = orjson
except ImportError:
    pass


class ORJSONDriver(BaseDriver):
    name = 'orjson'

    def __init__(self) -> None:
        if _orjson is None:
            raise ImportError("engine 'orjson' requires the optional dependency; install 'pyondb[orjson]'")
        self._orjson = _orjson

    def loads(self, data: bytes) -> Any:
        return self._orjson.loads(data)

    def _dumps(self, data: Any, indent: int) -> bytes:
        option = self._orjson.OPT_INDENT_2 if indent > 0 else None
        return self._orjson.dumps(data, option=option)
