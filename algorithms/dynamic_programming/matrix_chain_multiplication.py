"""Matrix chain multiplication (interval DP).

Idea
----
Multiplying matrices A (10x30), B (30x5), C (5x60) costs 4,500 scalar
multiplications as (AB)C but 27,000 as A(BC). The order matters a lot.
Given dimensions ``dims`` where matrix i is dims[i] x dims[i + 1], let
``cost[i][j]`` be the cheapest way to multiply matrices i..j. Try every split
point k between them:

    cost[i][j] = min(cost[i][k] + cost[k+1][j] + dims[i] * dims[k+1] * dims[j+1])

Fill by increasing interval length so smaller intervals are ready first. This
"interval DP" shape also solves burst balloons, optimal BST and polygon
triangulation.

Complexity
----------
Time:  O(n^3)
Space: O(n^2)
"""

from collections.abc import Sequence


def matrix_chain_order(dims: Sequence[int]) -> tuple[int, str]:
    """Return ``(min_cost, parenthesisation)`` for matrices named A, B, C, ..."""
    n = len(dims) - 1
    if n < 1:
        raise ValueError("need at least one matrix (two dimensions)")
    cost = [[0] * n for _ in range(n)]
    split = [[0] * n for _ in range(n)]
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            cost[i][j] = float("inf")  # type: ignore[assignment]
            for k in range(i, j):
                candidate = cost[i][k] + cost[k + 1][j] + dims[i] * dims[k + 1] * dims[j + 1]
                if candidate < cost[i][j]:
                    cost[i][j] = candidate
                    split[i][j] = k

    def show(i: int, j: int) -> str:
        if i == j:
            return chr(ord("A") + i)
        k = split[i][j]
        return f"({show(i, k)}{show(k + 1, j)})"

    return cost[0][n - 1], show(0, n - 1)
