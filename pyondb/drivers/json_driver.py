import json
from typing import Any

from pyondb.drivers.base import BaseDriver


class JSONDriver(BaseDriver):
    name = 'json'

    def loads(self, data: bytes) -> Any:
        return json.loads(data.decode('utf-8'))

    def _dumps(self, data: Any, indent: int) -> bytes:
        if indent > 0:
            text = json.dumps(data, indent=indent, ensure_ascii=False)
        else:
            text = json.dumps(data, separators=(',', ':'), ensure_ascii=False)
        return text.encode('utf-8')
