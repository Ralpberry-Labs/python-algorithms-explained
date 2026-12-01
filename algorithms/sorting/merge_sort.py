"""Merge sort.

Idea
----
Divide and conquer: split the list in half, sort each half recursively, then
merge the two sorted halves by repeatedly taking the smaller front element.
Using ``<=`` while merging keeps equal elements in their original order.

Complexity
----------
Time:  O(n log n) in every case (log n levels, O(n) merge work per level)
Space: O(n) extra for the merged lists. Stable.

When to use
-----------
When you need guaranteed O(n log n) and stability, or when sorting linked
lists or data that does not fit in memory (external merge sort).
"""

from typing import Sequence, TypeVar

T = TypeVar("T")


def merge(left: Sequence[T], right: Sequence[T]) -> list[T]:
    """Merge two already-sorted sequences into one sorted list."""
    merged: list[T] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:  # type: ignore[operator]
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def merge_sort(items: Sequence[T]) -> list[T]:
    """Return a new sorted list; the input is not modified."""
    if len(items) <= 1:
        return list(items)
    mid = len(items) // 2
    return merge(merge_sort(items[:mid]), merge_sort(items[mid:]))
