import pytest

from algorithms.dynamic_programming.coin_change import count_ways, min_coins
from algorithms.dynamic_programming.edit_distance import edit_distance
from algorithms.dynamic_programming.fibonacci import fib, fib_memo, fib_naive
from algorithms.dynamic_programming.knapsack import knapsack
from algorithms.dynamic_programming.longest_common_subsequence import lcs
from algorithms.dynamic_programming.longest_increasing_subsequence import lis_length


def test_fibonacci_variants_agree():
    expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
    assert [fib(n) for n in range(11)] == expected
    assert [fib_memo(n) for n in range(11)] == expected
    assert [fib_naive(n) for n in range(11)] == expected
    assert fib(90) == 2880067194370816120
    with pytest.raises(ValueError):
        fib(-1)


def test_knapsack():
    assert knapsack([1, 3, 4, 5], [1, 4, 5, 7], 7) == 9
    assert knapsack([10], [100], 5) == 0
    assert knapsack([], [], 10) == 0


def test_lcs():
    assert len(lcs("ABCBDAB", "BDCABA")) == 4
    assert lcs("abcde", "ace") == "ace"
    assert lcs("abc", "xyz") == ""


def test_edit_distance():
    assert edit_distance("kitten", "sitting") == 3
    assert edit_distance("", "abc") == 3
    assert edit_distance("same", "same") == 0
    assert edit_distance("horse", "ros") == 3


def test_lis():
    assert lis_length([10, 9, 2, 5, 3, 7, 101, 18]) == 4
    assert lis_length([7, 7, 7]) == 1
    assert lis_length([]) == 0


def test_coin_change():
    assert min_coins([1, 2, 5], 11) == 3
    assert min_coins([2], 3) == -1
    assert min_coins([1, 3, 4], 6) == 2  # greedy would say 3
    assert min_coins([1], 0) == 0
    assert count_ways([1, 2, 5], 5) == 4
    assert count_ways([2], 3) == 0


def test_matrix_chain():
    from algorithms.dynamic_programming.matrix_chain_multiplication import matrix_chain_order

    assert matrix_chain_order([10, 30, 5, 60]) == (4500, "((AB)C)")
    assert matrix_chain_order([40, 20, 30, 10, 30])[0] == 26000
    assert matrix_chain_order([5, 10]) == (0, "A")
    with pytest.raises(ValueError):
        matrix_chain_order([5])


def test_subset_sum():
    from algorithms.dynamic_programming.subset_sum import can_partition, subset_sum, subset_sum_bits

    nums = [3, 34, 4, 12, 5, 2]
    for target in range(0, 70):
        assert subset_sum(nums, target) == subset_sum_bits(nums, target)
    assert subset_sum(nums, 9) and not subset_sum(nums, 30)
    assert can_partition([1, 5, 11, 5])
    assert not can_partition([1, 2, 3, 5])
    with pytest.raises(ValueError):
        subset_sum([-1], 3)
