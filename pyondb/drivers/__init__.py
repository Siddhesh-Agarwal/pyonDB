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
    choices = ', '.join(sorted(_DRIVERS))
    if not isinstance(engine, str):
        raise ValueError(f'unknown engine {engine!r}; choose from {choices}')
    try:
        driver_cls = _DRIVERS[engine.lower()]
    except KeyError:
        raise ValueError(f'unknown engine {engine!r}; choose from {choices}') from None
    return driver_cls()


__all__ = ['BaseDriver', 'JSONDriver', 'UJSONDriver', 'ORJSONDriver', 'get_driver']
