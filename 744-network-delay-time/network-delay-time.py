import heapq

class Solution:
    def networkDelayTime(self, times, n, k):
        # Build adjacency list (1-indexed)
        graph = [[] for _ in range(n + 1)]
        for u, v, w in times:
            graph[u].append((v, w))
        
        # Dijkstra's algorithm
        dist = [float('inf')] * (n + 1)
        dist[k] = 0
        heap = [(0, k)]
        
        while heap:
            d, node = heapq.heappop(heap)
            if d > dist[node]:
                continue  # stale entry
            for neighbor, weight in graph[node]:
                new_d = d + weight
                if new_d < dist[neighbor]:
                    dist[neighbor] = new_d
                    heapq.heappush(heap, (new_d, neighbor))
        
        # Check if all nodes reachable
        max_dist = 0
        for i in range(1, n + 1):
            if dist[i] == float('inf'):
                return -1
            max_dist = max(max_dist, dist[i])
        
        return max_dist