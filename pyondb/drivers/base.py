import math
from abc import ABC
from abc import abstractmethod
from typing import Any


class BaseDriver(ABC):
    name: str

    @abstractmethod
    def loads(self, data: bytes) -> Any:
        ...

    def dumps(self, data: Any, indent: int = 0) -> bytes:
        _validate(data)
        return self._dumps(data, indent)

    @abstractmethod
    def _dumps(self, data: Any, indent: int) -> bytes:
        ...


def _validate(value: Any) -> None:
    if isinstance(value, float):
        if not math.isfinite(value):
            raise ValueError('non-finite floats (NaN/Infinity) are not supported')
    elif isinstance(value, int) and not isinstance(value, bool):
        if not (-(2**63) <= value <= (2**64 - 1)):
            raise TypeError('integers must fit in the 64-bit range')
    elif isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                raise TypeError('JSON object keys must be str')
            _validate(item)
    elif isinstance(value, (list, tuple)):
        for item in value:
            _validate(item)
