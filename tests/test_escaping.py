import ast

import pytest

import uncurl

PAYLOAD = """x' + __import__("os").getcwd() + '"""


def test_body_and_url_stay_string_literals():
    command = "curl 'http://e.com/a\"+x+\"' --data " + "'" + PAYLOAD.replace("'", "'\\''") + "'"
    call = ast.parse(uncurl.parse(command)).body[0].value

    assert ast.literal_eval(call.args[0]) == 'http://e.com/a"+x+"'
    data = next(k.value for k in call.keywords if k.arg == "data")
    assert ast.literal_eval(data) == PAYLOAD


def test_method_must_be_a_name():
    with pytest.raises(ValueError):
        uncurl.parse("curl http://e.com -X 'get(1);x'")
