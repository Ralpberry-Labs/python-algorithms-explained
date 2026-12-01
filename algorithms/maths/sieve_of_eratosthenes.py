"""Sieve of Eratosthenes.

Idea
----
Write down 2..n. The first unmarked number is prime; cross out all its
multiples. Start crossing out at p*p, because smaller multiples were already
crossed out by smaller primes, and stop once p*p > n.

Complexity
----------
Time:  O(n log log n)
Space: O(n)
"""


def primes_up_to(n: int) -> list[int]:
    """Return all primes <= ``n``."""
    if n < 2:
        return []
    is_prime = bytearray([1]) * (n + 1)
    is_prime[0] = is_prime[1] = 0
    p = 2
    while p * p <= n:
        if is_prime[p]:
            is_prime[p * p :: p] = bytes(len(range(p * p, n + 1, p)))
        p += 1
    return [i for i, flag in enumerate(is_prime) if flag]
