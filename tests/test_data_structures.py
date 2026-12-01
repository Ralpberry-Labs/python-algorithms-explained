import pytest

from algorithms.data_structures.binary_search_tree import BinarySearchTree
from algorithms.data_structures.linked_list import LinkedList
from algorithms.data_structures.lru_cache import LRUCache
from algorithms.data_structures.min_heap import MinHeap
from algorithms.data_structures.queue import Queue
from algorithms.data_structures.stack import Stack, is_balanced
from algorithms.data_structures.trie import Trie
from algorithms.data_structures.union_find import UnionFind


def test_stack():
    s: Stack[int] = Stack()
    s.push(1)
    s.push(2)
    assert s.peek() == 2
    assert s.pop() == 2
    assert len(s) == 1
    s.pop()
    with pytest.raises(IndexError):
        s.pop()


@pytest.mark.parametrize("text,ok", [("([]{})", True), ("([)]", False), ("((", False), ("", True), (")", False)])
def test_is_balanced(text, ok):
    assert is_balanced(text) is ok


def test_queue():
    q: Queue[int] = Queue()
    for i in range(3):
        q.enqueue(i)
    assert q.dequeue() == 0
    q.enqueue(3)
    assert [q.dequeue() for _ in range(3)] == [1, 2, 3]
    with pytest.raises(IndexError):
        q.peek()


def test_linked_list():
    ll = LinkedList([1, 2, 3])
    ll.push_front(0)
    assert list(ll) == [0, 1, 2, 3]
    assert ll.remove(3) and not ll.remove(42)
    ll.append(4)
    assert list(ll) == [0, 1, 2, 4]
    ll.reverse()
    assert list(ll) == [4, 2, 1, 0]
    ll.append(-1)
    assert list(ll) == [4, 2, 1, 0, -1]
    assert len(ll) == 5


def test_bst():
    tree = BinarySearchTree([50, 30, 70, 20, 40, 60, 80])
    assert list(tree.inorder()) == [20, 30, 40, 50, 60, 70, 80]
    assert 40 in tree and 45 not in tree
    tree.delete(50)  # two children
    tree.delete(20)  # leaf
    tree.delete(30)  # one child
    assert list(tree.inorder()) == [40, 60, 70, 80]
    assert tree.height() == 3


def test_min_heap():
    heap = MinHeap([5, 3, 8, 1])
    heap.push(0)
    heap.push(9)
    assert heap.peek() == 0
    assert [heap.pop() for _ in range(len(heap))] == [0, 1, 3, 5, 8, 9]
    with pytest.raises(IndexError):
        heap.pop()


def test_union_find():
    uf = UnionFind(range(6))
    assert uf.groups == 6
    assert uf.union(0, 1) and uf.union(1, 2)
    assert not uf.union(0, 2)
    uf.union(3, 4)
    assert uf.connected(0, 2) and not uf.connected(2, 3)
    assert uf.groups == 3


def test_trie():
    t = Trie(["car", "cart", "care", "dog"])
    assert "car" in t and "ca" not in t
    assert t.starts_with("ca") and not t.starts_with("x")
    assert t.words_with_prefix("car") == ["car", "care", "cart"]
    assert t.words_with_prefix("z") == []


def test_lru_cache():
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    assert cache.get("a") == 1  # a is now most recent
    cache.put("c", 3)  # evicts b
    assert "b" not in cache
    assert cache.get("c") == 3 and len(cache) == 2
    with pytest.raises(ValueError):
        LRUCache(0)


def test_fenwick_tree():
    import random

    from algorithms.data_structures.fenwick_tree import FenwickTree

    rng = random.Random(11)
    data = [rng.randint(-10, 10) for _ in range(40)]
    ft = FenwickTree(data)
    for _ in range(200):
        i = rng.randrange(len(data))
        delta = rng.randint(-5, 5)
        data[i] += delta
        ft.add(i, delta)
        lo = rng.randrange(len(data))
        hi = rng.randrange(lo, len(data))
        assert ft.range_sum(lo, hi) == sum(data[lo : hi + 1])
    assert FenwickTree(5).prefix_sum(5) == 0


def test_segment_tree():
    import random

    from algorithms.data_structures.segment_tree import SegmentTree

    rng = random.Random(13)
    data = [rng.randint(0, 100) for _ in range(33)]
    st = SegmentTree(data)
    sums = SegmentTree(data, combine=lambda a, b: a + b, identity=0)
    for _ in range(200):
        i = rng.randrange(len(data))
        data[i] = rng.randint(0, 100)
        st.update(i, data[i])
        sums.update(i, data[i])
        lo = rng.randrange(len(data))
        hi = rng.randrange(lo, len(data))
        assert st.query(lo, hi) == min(data[lo : hi + 1])
        assert sums.query(lo, hi) == sum(data[lo : hi + 1])
