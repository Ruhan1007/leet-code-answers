class Solution:
    def trapRainWater(self, heightMap: List[List[int]]) -> int:
        import heapq

        m, n = len(heightMap), len(heightMap[0])

        if m < 3 or n < 3:
            return 0

        visited = [[False] * n for _ in range(m)]
        heap = []

        for i in range(m):
            for j in (0, n - 1):
                heapq.heappush(heap, (heightMap[i][j], i, j))
                visited[i][j] = True

        for j in range(1, n - 1):
            for i in (0, m - 1):
                heapq.heappush(heap, (heightMap[i][j], i, j))
                visited[i][j] = True

        water = 0
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        while heap:
            height, x, y = heapq.heappop(heap)

            for dx, dy in directions:
                nx, ny = x + dx, y + dy

                if 0 <= nx < m and 0 <= ny < n and not visited[nx][ny]:
                    visited[nx][ny] = True

                    if heightMap[nx][ny] < height:
                        water += height - heightMap[nx][ny]

                    heapq.heappush(heap, (max(height, heightMap[nx][ny]), nx, ny))

        return water