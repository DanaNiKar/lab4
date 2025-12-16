"""
Реализация k-d дерева для двумерного пространства
"""

from typing import Any, Optional, Tuple, List

Point = Tuple[float, float]


class KDNode:
    """Узел k-d дерева"""
    def __init__(self, point: Point, data: Any, axis: int):
        self.point = point
        self.data = data
        self.axis = axis
        self.left: Optional["KDNode"] = None
        self.right: Optional["KDNode"] = None


class KDTree:
    """k-d дерево для 2D точек"""
    def __init__(self):
        self.root: Optional[KDNode] = None

    def insert(self, point: Point, data: Any) -> None:
        """Вставка точки в дерево"""
        self.root = self._insert(self.root, point, data, 0)

    def _insert(self, node, point, data, depth):
        if node is None:
            return KDNode(point, data, depth % 2)

        axis = node.axis
        if point[axis] < node.point[axis]:
            node.left = self._insert(node.left, point, data, depth + 1)
        else:
            node.right = self._insert(node.right, point, data, depth + 1)
        return node

    def nearest(self, target: Point) -> Optional[KDNode]:
        """Поиск ближайшего узла по евклидову расстоянию"""
        best = {"node": None, "dist2": float("inf")}

        def dist2(a, b):
            return (a[0] - b[0])**2 + (a[1] - b[1])**2

        def search(node):
            if node is None:
                return

            d = dist2(target, node.point)
            if d < best["dist2"]:
                best["dist2"] = d
                best["node"] = node

            axis = node.axis
            diff = target[axis] - node.point[axis]

            first = node.left if diff < 0 else node.right
            second = node.right if diff < 0 else node.left

            search(first)
            if diff * diff < best["dist2"]:
                search(second)

        search(self.root)
        return best["node"]

    def range_search(self, xmin, ymin, xmax, ymax) -> List[KDNode]:
        """Поиск всех точек в прямоугольной области"""
        result = []

        def inside(p):
            return xmin <= p[0] <= xmax and ymin <= p[1] <= ymax

        def dfs(node):
            if node is None:
                return
            if inside(node.point):
                result.append(node)

            axis = node.axis
            if node.left and ((axis == 0 and xmin <= node.point[0]) or (axis == 1 and ymin <= node.point[1])):
                dfs(node.left)
            if node.right and ((axis == 0 and xmax >= node.point[0]) or (axis == 1 and ymax >= node.point[1])):
                dfs(node.right)

        dfs(self.root)
        return result

    def delete(self, point: Point) -> bool:
        """Удаление точки из дерева"""
        deleted = {"ok": False}
        self.root = self._delete(self.root, point, 0, deleted)
        return deleted["ok"]

    def _find_min(self, node, dim, depth):
        if node is None:
            return None
        axis = depth % 2
        if axis == dim:
            return node if node.left is None else self._find_min(node.left, dim, depth + 1)

        left = self._find_min(node.left, dim, depth + 1)
        right = self._find_min(node.right, dim, depth + 1)

        best = node
        for c in (left, right):
            if c and c.point[dim] < best.point[dim]:
                best = c
        return best

    def _delete(self, node, point, depth, deleted):
        if node is None:
            return None

        axis = depth % 2

        if node.point == point:
            deleted["ok"] = True
            if node.right:
                m = self._find_min(node.right, axis, depth + 1)
                node.point, node.data = m.point, m.data
                node.right = self._delete(node.right, m.point, depth + 1, {"ok": False})
                return node
            if node.left:
                m = self._find_min(node.left, axis, depth + 1)
                node.point, node.data = m.point, m.data
                node.left = self._delete(node.left, m.point, depth + 1, {"ok": False})
                return node
            return None

        if point[axis] < node.point[axis]:
            node.left = self._delete(node.left, point, depth + 1, deleted)
        else:
            node.right = self._delete(node.right, point, depth + 1, deleted)
        return node
