import pytest

from testbed import chunk


def test_chunk_even():
    assert chunk([1, 2, 3, 4], 2) == [[1, 2], [3, 4]]


def test_chunk_keeps_last_partial_chunk():
    assert chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
    assert chunk([1], 2) == [[1]]


def test_chunk_empty():
    assert chunk([], 2) == []


def test_chunk_bad_size():
    with pytest.raises(ValueError):
        chunk([1], 0)
