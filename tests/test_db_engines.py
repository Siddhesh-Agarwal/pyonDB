import pytest

from pyondb import PyonDB


@pytest.mark.parametrize('engine', ['json', 'ujson', 'orjson'])
def test_pyon_db_round_trip(tmpdir, engine):
    if engine != 'json':
        pytest.importorskip(engine)
    db = PyonDB(str(tmpdir.join('db.json')), engine=engine)
    item_id = db.add({'name': 'a', 'age': 1})
    assert db.get_by_id(item_id) == {'name': 'a', 'age': 1}
    assert db.get_all() == {item_id: {'name': 'a', 'age': 1}}


def test_default_engine_is_json(tmpdir):
    db = PyonDB(str(tmpdir.join('db.json')))
    assert db.driver.name == 'json'
