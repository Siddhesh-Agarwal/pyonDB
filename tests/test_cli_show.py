import json

from typer.testing import CliRunner

from pyondb.cli import app

runner = CliRunner()

TEST_DATA = {
    'version': 2,
    'keys': ['age', 'name', 'place'],
    'data': {
        '219520953066905460': {'name': 'ad0', 'age': 0, 'place': 'US'},
        '110180374400879352': {'name': 'ad1', 'age': 1, 'place': 'US'},
        '224980674034561069': {'name': 'ad2', 'age': 7, 'place': 'UK'},
    },
}


SUCCESS_TEST_OUTPUT = """+--------------------+-----+------+-------+
|         id         | age | name | place |
+--------------------+-----+------+-------+
| 219520953066905460 |  0  | ad0  |   US  |
| 110180374400879352 |  1  | ad1  |   US  |
| 224980674034561069 |  7  | ad2  |   UK  |
+--------------------+-----+------+-------+
"""


def test_cli_show(tmpdir):
    f = tmpdir.join('test.json')
    f.write(json.dumps(TEST_DATA))

    result = runner.invoke(app, ['show', f.strpath])
    assert result.exit_code == 0
    assert result.stdout == SUCCESS_TEST_OUTPUT


def test_cli_show_no_prettytable_installed(tmpdir, mocker):
    f = tmpdir.join('test.json')
    f.write(json.dumps(TEST_DATA))
    mocker.patch('pyondb.utils.PRETTYTABLE', False)

    result = runner.invoke(app, ['show', f.strpath])
    assert result.exit_code == 1
    assert result.stdout == 'install prettytable (pip3 install prettytable) to run the following command\n'


def test_cli_show_v1_db(tmpdir):
    f = tmpdir.join('test.json')
    f.write(json.dumps({'data': [{'name': 'ad', 'age': 1, 'id': 353634357}]}))

    result = runner.invoke(app, ['show', f.strpath])
    assert result.exit_code == 1
    assert result.stdout == 'the DB must be a v2 DB, you can use the migrate command to the convert your DB\n'
