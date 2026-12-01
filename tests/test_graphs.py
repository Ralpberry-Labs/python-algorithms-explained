import pytest

from algorithms.graphs.bellman_ford import bellman_ford
from algorithms.graphs.breadth_first_search import bfs_order, shortest_path
from algorithms.graphs.depth_first_search import dfs_order, dfs_recursive, has_cycle
from algorithms.graphs.dijkstra import dijkstra
from algorithms.graphs.floyd_warshall import INF, floyd_warshall
from algorithms.graphs.kruskal import kruskal
from algorithms.graphs.prim import prim
from algorithms.graphs.topological_sort import topological_sort

GRAPH = {
    "A": ["B", "C"],
    "B": ["D"],
    "C": ["D", "E"],
    "D": ["F"],
    "E": ["F"],
    "F": [],
}


def test_bfs():
    assert bfs_order(GRAPH, "A") == ["A", "B", "C", "D", "E", "F"]
    assert shortest_path(GRAPH, "A", "F") == ["A", "B", "D", "F"]
    assert shortest_path(GRAPH, "F", "A") is None
    assert shortest_path(GRAPH, "A", "A") == ["A"]


def test_dfs():
    expected = ["A", "B", "D", "F", "C", "E"]
    assert dfs_order(GRAPH, "A") == expected
    assert dfs_recursive(GRAPH, "A") == expected


def test_has_cycle():
    assert not has_cycle(GRAPH)
    assert has_cycle({1: [2], 2: [3], 3: [1]})
    assert has_cycle({1: [1]})


def test_topological_sort():
    order = topological_sort(GRAPH)
    position = {node: i for i, node in enumerate(order)}
    for u, vs in GRAPH.items():
        for v in vs:
            assert position[u] < position[v]
    with pytest.raises(ValueError):
        topological_sort({1: [2], 2: [1]})


WEIGHTED = {
    "s": [("a", 1), ("b", 4)],
    "a": [("b", 2), ("c", 6)],
    "b": [("c", 3)],
    "c": [],
}


def test_dijkstra():
    assert dijkstra(WEIGHTED, "s") == {"s": 0, "a": 1, "b": 3, "c": 6}
    with pytest.raises(ValueError):
        dijkstra({"x": [("y", -1)]}, "x")


def test_bellman_ford():
    edges = [("s", "a", 4), ("s", "b", 5), ("b", "a", -3), ("a", "c", 2)]
    dist = bellman_ford(["s", "a", "b", "c", "z"], edges, "s")
    assert dist == {"s": 0, "a": 2, "b": 5, "c": 4, "z": float("inf")}
    with pytest.raises(ValueError):
        bellman_ford([1, 2], [(1, 2, 1), (2, 1, -2)], 1)


def test_floyd_warshall():
    w = [
        [0, 3, INF, 7],
        [8, 0, 2, INF],
        [5, INF, 0, 1],
        [2, INF, INF, 0],
    ]
    assert floyd_warshall(w) == [
        [0, 3, 5, 6],
        [5, 0, 2, 3],
        [3, 6, 0, 1],
        [2, 5, 7, 0],
    ]


EDGES = [("a", "b", 4), ("a", "c", 1), ("b", "c", 2), ("b", "d", 5), ("c", "d", 8)]


def test_kruskal():
    total, chosen = kruskal("abcd", EDGES)
    assert total == 8
    assert len(chosen) == 3


def test_prim_matches_kruskal():
    graph: dict[str, list[tuple[str, float]]] = {n: [] for n in "abcd"}
    for u, v, w in EDGES:
        graph[u].append((v, w))
        graph[v].append((u, w))
    assert prim(graph, "a") == kruskal("abcd", EDGES)[0]


def test_a_star():
    from algorithms.graphs.a_star import a_star

    grid = [
        "....#",
        ".##.#",
        "...#.",
        "#....",
    ]
    path = a_star(grid, (0, 0), (3, 4))
    assert path is not None
    assert path[0] == (0, 0) and path[-1] == (3, 4)
    assert len(path) - 1 == 7  # optimal number of moves
    assert all(abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1 for a, b in zip(path, path[1:]))
    assert a_star([".#", "#."], (0, 0), (1, 1)) is None


def test_strongly_connected_components():
    from algorithms.graphs.strongly_connected_components import strongly_connected_components

    graph = {1: [2], 2: [3], 3: [1, 4], 4: [5], 5: [6], 6: [4], 7: [6, 8], 8: []}
    comps = strongly_connected_components(graph)
    assert sorted(map(sorted, comps)) == [[1, 2, 3], [4, 5, 6], [7], [8]]


def test_bipartite():
    from algorithms.graphs.bipartite import is_bipartite, two_colouring

    square = {0: [1, 3], 1: [0, 2], 2: [1, 3], 3: [0, 2]}
    colours = two_colouring(square)
    assert colours is not None
    assert all(colours[u] != colours[v] for u in square for v in square[u])
    triangle = {0: [1, 2], 1: [0, 2], 2: [0, 1]}
    assert not is_bipartite(triangle)
    assert is_bipartite({0: [], 1: []})
