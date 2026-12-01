"""Strongly connected components (Kosaraju's algorithm).

Idea
----
In a directed graph, a strongly connected component (SCC) is a maximal set of
nodes where every node can reach every other. Kosaraju uses two DFS passes:

1. DFS the graph and record nodes in order of *finishing* time.
2. Reverse every edge. Process nodes in decreasing finish time; each DFS in
   the reversed graph collects exactly one SCC.

Why it works: the node that finishes last belongs to a "source" component.
With edges reversed, that component becomes a sink, so a DFS from it cannot
leak into other components.

Complexity
----------
Time:  O(V + E)
Space: O(V + E) for the reversed graph

Used for: 2-SAT, finding cycles of mutual dependency, condensing a graph into
a DAG of components.
"""

from collections import defaultdict
from collections.abc import Hashable, Mapping, Sequence
from typing import TypeVar

N = TypeVar("N", bound=Hashable)


def strongly_connected_components(graph: Mapping[N, Sequence[N]]) -> list[set[N]]:
    nodes = set(graph) | {v for vs in graph.values() for v in vs}
    order: list[N] = []
    seen: set[N] = set()
    for root in graph:
        if root in seen:
            continue
        seen.add(root)
        stack = [(root, iter(graph.get(root, ())))]
        while stack:  # iterative DFS that records finish order
            node, children = stack[-1]
            for child in children:
                if child not in seen:
                    seen.add(child)
                    stack.append((child, iter(graph.get(child, ()))))
                    break
            else:
                order.append(node)
                stack.pop()
    order.extend(n for n in nodes if n not in seen)

    reverse: dict[N, list[N]] = defaultdict(list)
    for u, vs in graph.items():
        for v in vs:
            reverse[v].append(u)

    components: list[set[N]] = []
    assigned: set[N] = set()
    for node in reversed(order):
        if node in assigned:
            continue
        component = {node}
        assigned.add(node)
        stack2 = [node]
        while stack2:
            u = stack2.pop()
            for v in reverse[u]:
                if v not in assigned:
                    assigned.add(v)
                    component.add(v)
                    stack2.append(v)
        components.append(component)
    return components
