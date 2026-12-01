import json

from typer.testing import CliRunner

from pyondb.cli import app

runner = CliRunner()

TEST_DATA_1 = {
    'version': 2,
    'keys': ['test'],
    'data': {'211194894507061604': {'test': '3'}, '107314111299174914': {'test': '4'}},
}


TEST_DATA_2 = {
    'version': 2,
    'keys': ['test'],
    'data': {'211194894507061605': {'test': '3'}, '107314111299174916': {'test': '4'}},
}


TEST_DATA_ERR_KEYS = {
    'version': 2,
    'keys': ['age'],
    'data': {'211194894507061605': {'age': '3'}, '107314111299174916': {'age': '4'}},
}

FINAL_DATA = {
    'version': 2,
    'keys': ['test'],
    'data': {
        '211194894507061604': {'test': '3'},
        '107314111299174914': {'test': '4'},
        '211194894507061605': {'test': '3'},
        '107314111299174916': {'test': '4'},
    },
}


def test_cli_merge_no_files(tmpdir):
    f3 = tmpdir.join('new_test.json')

    result = runner.invoke(app, ['merge', '-o', f3.strpath])
    assert result.exit_code == 0
    assert result.stdout == "DB's merged successfully\n"
    assert f3.read() == json.dumps({'version': 2, 'keys': [], 'data': {}}, separators=(',', ':'))


def test_cli_merge(tmpdir):
    f1 = tmpdir.join('test1.json')
    f2 = tmpdir.join('test2.json')
    f3 = tmpdir.join('new_test.json')

    f1.write(json.dumps(TEST_DATA_1))
    f2.write(json.dumps(TEST_DATA_2))

    result = runner.invoke(app, ['merge', f1.strpath, f2.strpath, '-o', f3.strpath])
    assert result.exit_code == 0
    assert result.stdout == "DB's merged successfully\n"
    assert f3.read() == json.dumps(FINAL_DATA, separators=(',', ':'), ensure_ascii=False)


def test_cli_merge_key_mismatch(tmpdir):
    f1 = tmpdir.join('test1.json')
    f2 = tmpdir.join('test2.json')

    f1.write(json.dumps(TEST_DATA_1))
    f2.write(json.dumps(TEST_DATA_ERR_KEYS))

    result = runner.invoke(app, ['merge', f1.strpath, f2.strpath, '-o', 'test'])
    assert result.exit_code == 1
    assert result.stderr == "All the DB's must have the same keys\n"
    assert result.stdout == ''
