from typing import Any

from pyondb.drivers.base import BaseDriver

_ujson: Any = None
try:
    import ujson

    _ujson = ujson
except ImportError:
    pass


class UJSONDriver(BaseDriver):
    name = 'ujson'

    def __init__(self) -> None:
        if _ujson is None:
            raise ImportError("engine 'ujson' requires the optional dependency; install 'pyondb[ujson]'")
        self._ujson = _ujson

    def loads(self, data: bytes) -> Any:
        return self._ujson.loads(data.decode('utf-8'))

    def _dumps(self, data: Any, indent: int) -> bytes:
        text = self._ujson.dumps(
            data,
            indent=indent if indent > 0 else 0,
            ensure_ascii=False,
            escape_forward_slashes=False,
        )
        return text.encode('utf-8')
