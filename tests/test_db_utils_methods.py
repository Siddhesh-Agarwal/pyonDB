import json
from pathlib import Path
from typing import Any

import orjson
import pytest

from pysondb.db import PysonDB
from pysondb.db_types import DBSchemaType

SAMPLE_DATA: DBSchemaType = {
    'version': 2,
    'keys': ['a', 'b', 'c'],
    'data': {'384753047545745': {'a': 1, 'b': 'something', 'c': True}},
}


def test_load(tmpdir):
    f = tmpdir.join('test.json')
    f.write(json.dumps(SAMPLE_DATA))

    db = PysonDB(f.strpath)
    assert db._load_file() == SAMPLE_DATA


def test_dump(tmpdir):
    f = tmpdir.join('test.json')

    db = PysonDB(f.strpath)
    db._dump_file(SAMPLE_DATA)
    assert f.read() == orjson.dumps(SAMPLE_DATA).decode('utf-8')


def test_dump_with_indent(tmpdir):
    f = tmpdir.join('test.json')

    db = PysonDB(f.strpath, indent=2)
    db._dump_file(SAMPLE_DATA)
    assert f.read() == orjson.dumps(SAMPLE_DATA, option=orjson.OPT_INDENT_2).decode('utf-8')


def test_dump_with_legacy_indent_value(tmpdir):
    f = tmpdir.join('test.json')

    db = PysonDB(f.strpath, indent=4)
    db._dump_file(SAMPLE_DATA)
    assert f.read() == orjson.dumps(SAMPLE_DATA, option=orjson.OPT_INDENT_2).decode('utf-8')


def test_dump_writes_raw_utf8(tmpdir):
    f = tmpdir.join('test.json')
    data: DBSchemaType = {'version': 2, 'keys': ['name'], 'data': {'1': {'name': 'é'}}}

    db = PysonDB(f.strpath)
    db._dump_file(data)
    assert 'é' in f.read()
    assert db._load_file() == data


@pytest.mark.parametrize('value', [float('nan'), float('inf'), float('-inf')])
def test_dump_rejects_non_finite_float(tmpdir, value):
    f = tmpdir.join('test.json')
    db = PysonDB(f.strpath)
    original = f.read()
    data: dict[str, Any] = {'version': 2, 'keys': ['score'], 'data': {'1': {'score': value}}}

    with pytest.raises(ValueError, match='non-finite'):
        db._dump_file(data)
    assert f.read() == original


def test_dump_rejects_out_of_range_int_without_truncating(tmpdir):
    f = tmpdir.join('test.json')
    db = PysonDB(f.strpath)
    original = f.read()
    data: dict[str, Any] = {'version': 2, 'keys': ['big'], 'data': {'1': {'big': 2**70}}}

    with pytest.raises(TypeError):
        db._dump_file(data)
    assert f.read() == original


def test_dump_rejects_non_string_key_without_truncating(tmpdir):
    f = tmpdir.join('test.json')
    db = PysonDB(f.strpath)
    original = f.read()
    data: dict[str, Any] = {'version': 2, 'keys': ['a'], 'data': {'1': {1: 'a'}}}

    with pytest.raises(TypeError):
        db._dump_file(data)
    assert f.read() == original


def test_gen_file_file_exists(tmpdir):
    f = tmpdir.join('test.json')
    f.write(json.dumps(SAMPLE_DATA, indent=4))
    PysonDB(f)

    assert f.read() == json.dumps(SAMPLE_DATA, indent=4)


def test_gen_file_file_does_not_exist(tmp_path):
    filename = tmp_path / 'test.json'
    PysonDB(filename)

    assert Path(filename).is_file()
    assert filename.read_text() == orjson.dumps({'version': 2, 'keys': [], 'data': {}}).decode('utf-8')
