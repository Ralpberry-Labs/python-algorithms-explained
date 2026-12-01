import random

import pytest

from algorithms.searching.binary_search import binary_search, lower_bound, upper_bound
from algorithms.searching.exponential_search import exponential_search
from algorithms.searching.linear_search import linear_search
from algorithms.searching.quickselect import quickselect

DATA = [1, 3, 3, 5, 8, 13, 21]


def test_linear_search():
    assert linear_search(DATA, 3) == 1
    assert linear_search(DATA, 4) == -1
    assert linear_search([], 1) == -1


@pytest.mark.parametrize("search", [binary_search, exponential_search])
def test_sorted_searches(search):
    for value in DATA:
        i = search(DATA, value)
        assert DATA[i] == value
    for missing in (0, 4, 22):
        assert search(DATA, missing) == -1
    assert search([], 5) == -1


def test_bounds():
    assert lower_bound(DATA, 3) == 1
    assert upper_bound(DATA, 3) == 3
    assert lower_bound(DATA, 0) == 0
    assert lower_bound(DATA, 100) == len(DATA)
    assert upper_bound(DATA, 3) - lower_bound(DATA, 3) == 2


def test_quickselect():
    rng = random.Random(1)
    data = [rng.randint(0, 100) for _ in range(50)]
    ordered = sorted(data)
    for k in range(len(data)):
        assert quickselect(data, k) == ordered[k]
    with pytest.raises(IndexError):
        quickselect([1, 2], 2)


def test_interpolation_search():
    from algorithms.searching.interpolation_search import interpolation_search

    data = list(range(0, 1000, 7))
    for i, v in enumerate(data):
        assert interpolation_search(data, v) == i
    assert interpolation_search(data, 8) == -1
    assert interpolation_search(data, 5000) == -1
    assert interpolation_search([5, 5, 5], 5) == 0
    assert interpolation_search([], 1) == -1
    skewed = [1, 2, 4, 8, 16, 1024, 1 << 20]
    assert all(interpolation_search(skewed, v) == i for i, v in enumerate(skewed))
