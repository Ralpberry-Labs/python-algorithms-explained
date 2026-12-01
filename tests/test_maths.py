import pytest

from algorithms.maths.fast_power import fast_power
from algorithms.maths.gcd_lcm import extended_gcd, gcd, lcm
from algorithms.maths.prime_factorization import is_prime, prime_factors
from algorithms.maths.sieve_of_eratosthenes import primes_up_to


def test_gcd_lcm():
    assert gcd(48, 18) == 6
    assert gcd(0, 7) == 7
    assert gcd(-12, 8) == 4
    assert lcm(4, 6) == 12
    assert lcm(0, 5) == 0


def test_extended_gcd():
    for a, b in [(240, 46), (17, 5), (7, 0)]:
        g, x, y = extended_gcd(a, b)
        assert g == gcd(a, b)
        assert a * x + b * y == g


def test_sieve():
    assert primes_up_to(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    assert primes_up_to(1) == []
    assert len(primes_up_to(10_000)) == 1229


def test_fast_power():
    assert fast_power(2, 10) == 1024
    assert fast_power(3, 0) == 1
    assert fast_power(7, 128, 13) == pow(7, 128, 13)
    assert fast_power(5, 3, 1) == 0
    with pytest.raises(ValueError):
        fast_power(2, -1)


def test_prime_factors():
    assert prime_factors(360) == [2, 2, 2, 3, 3, 5]
    assert prime_factors(97) == [97]
    assert prime_factors(2 * 3 * 101 * 101) == [2, 3, 101, 101]
    with pytest.raises(ValueError):
        prime_factors(1)


def test_is_prime_agrees_with_sieve():
    primes = set(primes_up_to(500))
    assert all(is_prime(n) == (n in primes) for n in range(-3, 501))


def test_miller_rabin_agrees_with_trial_division():
    from algorithms.maths.miller_rabin import is_probable_prime

    assert all(is_probable_prime(n) == is_prime(n) for n in range(-5, 5000))
    assert is_probable_prime(2_147_483_647)  # Mersenne prime 2^31 - 1
    assert is_probable_prime((1 << 61) - 1)  # Mersenne prime 2^61 - 1
    assert not is_probable_prime(3_215_031_751)  # strong pseudoprime to bases 2, 3, 5, 7
    assert not is_probable_prime(561)  # Carmichael number


def test_binomial():
    from math import comb

    from algorithms.maths.binomial_coefficient import comb_mod, pascal_row

    assert pascal_row(0) == [1]
    assert pascal_row(5) == [1, 5, 10, 10, 5, 1]
    assert pascal_row(20) == [comb(20, k) for k in range(21)]
    assert comb_mod(10, 3) == 120
    assert comb_mod(1000, 500) == comb(1000, 500) % 1_000_000_007
    assert comb_mod(5, 7) == 0
