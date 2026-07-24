"""Tests for string_utils."""
from src.string_utils import snake_to_camel, truncate


def test_snake_to_camel():
    assert snake_to_camel('hello_world') == 'helloWorld'
    assert snake_to_camel('single') == 'single'


def test_truncate():
    assert truncate('short', 80) == 'short'
    assert truncate('a' * 100, 20) == 'a' * 17 + '...'
