from collections import deque

class Solution:
    def countSpecialNodes(self, n: int, edges: list[list[int]], x: int, y: int, z: int) -> int:
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        def bfs(start):
            dist = [-1] * n
            dist[start] = 0
            q = deque([start])
            while q:
                u = q.popleft()
                for v in adj[u]:
                    if dist[v] == -1:
                        dist[v] = dist[u] + 1
                        q.append(v)
            return dist

        dx = bfs(x)
        dy = bfs(y)
        dz = bfs(z)

        count = 0
        for u in range(n):
            a, b, c = sorted((dx[u], dy[u], dz[u]))
            if a * a + b * b == c * c:
                count += 1

        return count

    def specialNodes(self, n: int, edges: list[list[int]], x: int, y: int, z: int) -> int:
        return self.countSpecialNodes(n, edges, x, y, z)

    def numberOfSpecialNodes(self, n: int, edges: list[list[int]], x: int, y: int, z: int) -> int:
        return self.countSpecialNodes(n, edges, x, y, z)