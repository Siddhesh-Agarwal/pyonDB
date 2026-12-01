from datetime import datetime
from decimal import Decimal
from typing import cast
from uuid import UUID

import pytest

from pyondb.drivers import JSONDriver
from pyondb.drivers import ORJSONDriver
from pyondb.drivers import UJSONDriver
from pyondb.drivers import get_driver


@pytest.fixture(params=[('json', JSONDriver), ('ujson', UJSONDriver), ('orjson', ORJSONDriver)])
def driver(request):
    engine, driver_cls = request.param
    if engine != 'json':
        pytest.importorskip(engine)
    return driver_cls()


def test_round_trip(driver):
    data = {'a': 1, 'b': ['x', True, None], 'c': {'d': 2}}
    assert driver.loads(driver.dumps(data)) == data


def test_compact_output(driver):
    assert driver.dumps({'a': 1}) == b'{"a":1}'


def test_indent_output(driver):
    out = driver.dumps({'a': {'b': 1}}, indent=2)
    assert b'\n  "a"' in out


def test_rejects_non_finite(driver):
    with pytest.raises(ValueError, match='non-finite'):
        driver.dumps({'a': float('nan')})


def test_rejects_non_string_key(driver):
    with pytest.raises(TypeError, match='keys must be str'):
        driver.dumps({1: 'a'})


def test_rejects_large_int(driver):
    with pytest.raises(TypeError, match='64-bit'):
        driver.dumps({'a': 2**70})


@pytest.mark.parametrize(
    'value',
    [
        Decimal('NaN'),
        Decimal('1e999'),
        datetime(2020, 1, 1),
        UUID('12345678-1234-5678-1234-567812345678'),
    ],
)
def test_rejects_non_portable_types(driver, value):
    with pytest.raises(TypeError, match='unsupported'):
        driver.dumps({'a': value})


def test_get_driver():
    assert isinstance(get_driver('json'), JSONDriver)
    assert isinstance(get_driver('JSON'), JSONDriver)
    with pytest.raises(ValueError, match='unknown engine'):
        get_driver('sqlite')
    with pytest.raises(ValueError, match='unknown engine'):
        get_driver(cast(str, None))


def test_missing_optional_engine(monkeypatch):
    import pyondb.drivers.orjson_driver as orjson_driver
    import pyondb.drivers.ujson_driver as ujson_driver

    monkeypatch.setattr(ujson_driver, '_ujson', None)
    monkeypatch.setattr(orjson_driver, '_orjson', None)
    with pytest.raises(ImportError, match=r'pyondb\[ujson\]'):
        ujson_driver.UJSONDriver()
    with pytest.raises(ImportError, match=r'pyondb\[orjson\]'):
        orjson_driver.ORJSONDriver()
