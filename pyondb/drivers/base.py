import math
from abc import ABC
from abc import abstractmethod
from typing import Any


class BaseDriver(ABC):
    name: str

    @abstractmethod
    def loads(self, data: bytes) -> Any: ...

    def dumps(self, data: Any, indent: int = 0) -> bytes:
        _validate(data)
        return self._dumps(data, indent)

    @abstractmethod
    def _dumps(self, data: Any, indent: int) -> bytes: ...


def _validate(value: Any) -> None:
    if value is None or isinstance(value, (str, bool)):
        return
    if isinstance(value, int):
        if not (-(2**63) <= value <= (2**64 - 1)):
            raise TypeError('integers must fit in the 64-bit range')
        return
    if isinstance(value, float):
        if not math.isfinite(value):
            raise ValueError('non-finite floats (NaN/Infinity) are not supported')
        return
    if isinstance(value, (list, tuple)):
        for item in value:
            _validate(item)
        return
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                raise TypeError('JSON object keys must be str')
            _validate(item)
        return
    raise TypeError(f'unsupported JSON value type: {type(value).__name__}')
