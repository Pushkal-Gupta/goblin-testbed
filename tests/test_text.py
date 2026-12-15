import pytest

from testbed import parse_bool, slugify


def test_slugify_simple():
    assert slugify("Hello World") == "hello-world"


def test_slugify_drops_punctuation():
    assert slugify("Hello, World!") == "hello-world"


@pytest.mark.parametrize("value", ["true", "yes", "1", "on"])
def test_parse_bool_true(value):
    assert parse_bool(value) is True


def test_parse_bool_rejects_junk():
    with pytest.raises(ValueError):
        parse_bool("maybe")
