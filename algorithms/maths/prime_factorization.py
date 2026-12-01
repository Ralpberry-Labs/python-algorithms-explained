"""Prime factorisation by trial division.

Idea
----
Divide out 2 as many times as possible, then try odd divisors 3, 5, 7, ...
Each time a divisor works, divide it out completely. You only need to test
divisors up to sqrt(n): if nothing that small divides the remaining n, then
the remaining n is itself prime.

Complexity
----------
Time:  O(sqrt(n))
Space: O(log n) for the list of factors
"""


def prime_factors(n: int) -> list[int]:
    """Return the prime factors of ``n`` (n >= 2) with multiplicity."""
    if n < 2:
        raise ValueError("n must be >= 2")
    factors: list[int] = []
    while n % 2 == 0:
        factors.append(2)
        n //= 2
    d = 3
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 2
    if n > 1:
        factors.append(n)
    return factors


def is_prime(n: int) -> bool:
    """Deterministic primality check by trial division."""
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0:
        return False
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True
