
class Solution:
    def findRedundantDirectedConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        parent = list(range(n + 1))
        candidate1 = candidate2 = None
        incoming = [None] * (n + 1)

        for u, v in edges:
            if incoming[v] is None:
                incoming[v] = [u, v]
            else:
                candidate1 = incoming[v]
                candidate2 = [u, v]
                break

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        for edge in edges:
            if edge == candidate2:
                continue
            u, v = edge
            pu, pv = find(u), find(v)
            if pu == pv:
                return candidate1 if candidate1 else edge
            parent[pu] = pv

        return candidate2
