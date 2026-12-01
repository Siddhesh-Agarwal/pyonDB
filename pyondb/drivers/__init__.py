from pyondb.drivers.base import BaseDriver
from pyondb.drivers.json_driver import JSONDriver
from pyondb.drivers.orjson_driver import ORJSONDriver
from pyondb.drivers.ujson_driver import UJSONDriver

_DRIVERS = {
    'json': JSONDriver,
    'ujson': UJSONDriver,
    'orjson': ORJSONDriver,
}


def get_driver(engine: str = 'json') -> BaseDriver:
    try:
        driver_cls = _DRIVERS[engine.lower()]
    except KeyError:
        choices = ', '.join(sorted(_DRIVERS))
        raise ValueError(f'unknown engine {engine!r}; choose from {choices}') from None
    return driver_cls()


__all__ = ['BaseDriver', 'JSONDriver', 'UJSONDriver', 'ORJSONDriver', 'get_driver']
