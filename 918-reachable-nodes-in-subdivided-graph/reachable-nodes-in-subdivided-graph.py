import heapq

class Solution:
    def reachableNodes(self, edges: list[list[int]], maxMoves: int, n: int) -> int:
        adj = [[] for _ in range(n)]
        for u, v, cnt in edges:
            w = cnt + 1
            adj[u].append((v, w))
            adj[v].append((u, w))

        INF = float('inf')
        dist = [INF] * n
        dist[0] = 0
        pq = [(0, 0)]

        while pq:
            d, u = heapq.heappop(pq)
            if d != dist[u]:
                continue
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heapq.heappush(pq, (nd, v))

        total = sum(1 for d in dist if d <= maxMoves)

        for u, v, cnt in edges:
            if cnt == 0:
                continue

            segments = []

            A = maxMoves - dist[u]
            if A >= 1:
                r = min(cnt, A)
                if r >= 1:
                    segments.append((1, r))

            B = maxMoves - dist[v]
            if B >= 1:
                l = max(1, cnt + 1 - B)
                if l <= cnt:
                    segments.append((l, cnt))

            if not segments:
                continue

            segments.sort()
            cur_l, cur_r = segments[0]
            count = 0

            for l, r in segments[1:]:
                if l <= cur_r + 1:
                    cur_r = max(cur_r, r)
                else:
                    count += cur_r - cur_l + 1
                    cur_l, cur_r = l, r

            count += cur_r - cur_l + 1
            total += count

        return total