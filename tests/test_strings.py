import pytest

from algorithms.strings.anagrams import group_anagrams, is_anagram
from algorithms.strings.kmp import kmp_search, prefix_function
from algorithms.strings.longest_palindromic_substring import longest_palindrome
from algorithms.strings.rabin_karp import rabin_karp


def naive(text, pattern):
    return [i for i in range(len(text) - len(pattern) + 1) if text[i : i + len(pattern)] == pattern]


@pytest.mark.parametrize("search", [kmp_search, rabin_karp])
@pytest.mark.parametrize(
    "text,pattern",
    [("abababca", "abab"), ("aaaaa", "aa"), ("hello world", "o"), ("abc", "d"), ("ab", "abc")],
)
def test_substring_search(search, text, pattern):
    assert search(text, pattern) == naive(text, pattern)


def test_prefix_function():
    assert prefix_function("aabaaab") == [0, 1, 0, 1, 2, 2, 3]


def test_longest_palindrome():
    assert longest_palindrome("babad") == "bab"
    assert longest_palindrome("cbbd") == "bb"
    assert longest_palindrome("forgeeksskeegfor") == "geeksskeeg"
    assert longest_palindrome("") == ""
    assert longest_palindrome("x") == "x"


def test_anagrams():
    assert is_anagram("listen", "silent")
    assert not is_anagram("rat", "car")
    groups = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    assert groups == [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]


def test_z_algorithm():
    from algorithms.strings.z_algorithm import z_array, z_search

    assert z_array("aabxaab") == [7, 1, 0, 0, 3, 1, 0]
    for text, pattern in [("abababca", "abab"), ("aaaaa", "aa"), ("abc", "d")]:
        assert z_search(text, pattern) == naive(text, pattern)


def test_manacher_matches_expand_around_centre():
    import random

    from algorithms.strings.manacher import manacher

    for s in ["babad", "cbbd", "forgeeksskeegfor", "a", "", "abacdfgdcaba"]:
        assert manacher(s) == longest_palindrome(s)
    rng = random.Random(5)
    for _ in range(200):
        s = "".join(rng.choice("ab") for _ in range(rng.randint(0, 15)))
        assert manacher(s) == longest_palindrome(s)
