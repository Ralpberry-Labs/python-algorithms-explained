import random

import pytest

from algorithms.sorting.bubble_sort import bubble_sort
from algorithms.sorting.counting_sort import counting_sort
from algorithms.sorting.heap_sort import heap_sort
from algorithms.sorting.insertion_sort import insertion_sort
from algorithms.sorting.merge_sort import merge, merge_sort
from algorithms.sorting.quick_sort import quick_sort
from algorithms.sorting.radix_sort import radix_sort
from algorithms.sorting.selection_sort import selection_sort

SORTS = [bubble_sort, selection_sort, insertion_sort, merge_sort, quick_sort, heap_sort, counting_sort]

CASES = [
    [],
    [1],
    [2, 1],
    [5, 2, 9, 1, 5, 6],
    [3, 3, 3],
    [-4, 10, 0, -1, 7],
    list(range(20, 0, -1)),
]


@pytest.mark.parametrize("sort", SORTS, ids=lambda f: f.__name__)
@pytest.mark.parametrize("case", CASES)
def test_sorts_match_builtin(sort, case):
    assert list(sort(list(case))) == sorted(case)


@pytest.mark.parametrize("sort", SORTS, ids=lambda f: f.__name__)
def test_sorts_random(sort):
    rng = random.Random(42)
    for _ in range(30):
        data = [rng.randint(-50, 50) for _ in range(rng.randint(0, 40))]
        assert list(sort(list(data))) == sorted(data)


def test_merge():
    assert merge([1, 4, 9], [2, 3, 10]) == [1, 2, 3, 4, 9, 10]


def test_merge_sort_does_not_mutate():
    data = [3, 1, 2]
    merge_sort(data)
    assert data == [3, 1, 2]


def test_stable_sorts_keep_order():
    records = [(2, "a"), (1, "b"), (2, "c"), (1, "d")]
    expected = [(1, "b"), (1, "d"), (2, "a"), (2, "c")]
    assert counting_sort(records, key=lambda r: r[0]) == expected


def test_radix_sort():
    data = [170, 45, 75, 90, 802, 24, 2, 66]
    assert radix_sort(data) == sorted(data)
    assert radix_sort([]) == []
    with pytest.raises(ValueError):
        radix_sort([1, -1])


def test_shell_sort():
    from algorithms.sorting.shell_sort import shell_sort

    rng = random.Random(7)
    for size in (0, 1, 5, 50, 3000):
        data = [rng.randint(-1000, 1000) for _ in range(size)]
        assert shell_sort(list(data)) == sorted(data)


def test_bucket_sort():
    from algorithms.sorting.bucket_sort import bucket_sort

    rng = random.Random(3)
    data = [rng.random() for _ in range(200)]
    assert bucket_sort(data) == sorted(data)
    assert bucket_sort([0.5, -2.0, 3.25, 3.25]) == [-2.0, 0.5, 3.25, 3.25]
    assert bucket_sort([4.0, 4.0]) == [4.0, 4.0]
    assert bucket_sort([]) == []
