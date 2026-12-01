import pytest

from pyondb.errors import IdDoesNotExistError
from pyondb.errors import PyonDBError
from pyondb.errors import SchemaTypeError
from pyondb.errors import UnknownKeyError


def test_pyon_db_error_is_an_exception():
    assert issubclass(PyonDBError, Exception)


@pytest.mark.parametrize('error', [UnknownKeyError, SchemaTypeError, IdDoesNotExistError])
def test_specific_errors_inherit_from_pyon_db_error(error):
    assert issubclass(error, PyonDBError)


@pytest.mark.parametrize('error', [PyonDBError, UnknownKeyError, SchemaTypeError, IdDoesNotExistError])
def test_errors_preserve_the_message(error):
    assert str(error('boom')) == 'boom'
