"""Binary search tree (BST).

Idea
----
Every node's left subtree holds smaller keys and its right subtree larger
keys, so search, insert and delete follow a single root-to-leaf path. An
in-order traversal (left, node, right) visits keys in sorted order.

Deleting a node with two children: replace its key with its in-order
successor (the smallest key in the right subtree), then delete that
successor, which has at most one child.

Complexity
----------
Search / insert / delete: O(h), where h is the height. h is O(log n) for a
balanced tree but O(n) if keys arrive sorted, which is why production code
uses self-balancing trees (AVL, red-black) or B-trees.
"""

from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from typing import Any


@dataclass
class TreeNode:
    key: Any
    left: "TreeNode | None" = None
    right: "TreeNode | None" = None


class BinarySearchTree:
    def __init__(self, keys: Iterable[Any] = ()) -> None:
        self.root: TreeNode | None = None
        for k in keys:
            self.insert(k)

    def insert(self, key: Any) -> None:
        """Insert ``key``; duplicates are ignored."""
        if self.root is None:
            self.root = TreeNode(key)
            return
        node = self.root
        while True:
            if key == node.key:
                return
            side = "left" if key < node.key else "right"
            child = getattr(node, side)
            if child is None:
                setattr(node, side, TreeNode(key))
                return
            node = child

    def __contains__(self, key: Any) -> bool:
        node = self.root
        while node is not None:
            if key == node.key:
                return True
            node = node.left if key < node.key else node.right
        return False

    def delete(self, key: Any) -> None:
        self.root = self._delete(self.root, key)

    def _delete(self, node: TreeNode | None, key: Any) -> TreeNode | None:
        if node is None:
            return None
        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left
            successor = node.right
            while successor.left is not None:
                successor = successor.left
            node.key = successor.key
            node.right = self._delete(node.right, successor.key)
        return node

    def inorder(self) -> Iterator[Any]:
        stack: list[TreeNode] = []
        node = self.root
        while stack or node is not None:
            while node is not None:
                stack.append(node)
                node = node.left
            node = stack.pop()
            yield node.key
            node = node.right

    def height(self) -> int:
        def h(n: TreeNode | None) -> int:
            return 0 if n is None else 1 + max(h(n.left), h(n.right))

        return h(self.root)
