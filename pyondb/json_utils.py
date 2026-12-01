import math
from pathlib import Path
from typing import Any

import orjson


def serialize(data: Any, indent: int = 0) -> bytes:
    _reject_non_finite(data)
    option = orjson.OPT_INDENT_2 if indent > 0 else None
    return orjson.dumps(data, option=option)


def write(filename: str, payload: bytes) -> None:
    Path(filename).write_bytes(payload)


def _reject_non_finite(value: Any) -> None:
    if isinstance(value, float):
        if not math.isfinite(value):
            raise ValueError('non-finite floats (NaN/Infinity) are not supported')
    elif isinstance(value, dict):
        for item in value.values():
            _reject_non_finite(item)
    elif isinstance(value, (list, tuple)):
        for item in value:
            _reject_non_finite(item)
