class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n = len(grid)

        # Min heap: (maximum elevation encountered, row, col)
        heap = [(grid[0][0], 0, 0)]

        visited = set()
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        while heap:
            time, r, c = heapq.heappop(heap)

            if (r, c) in visited:
                continue

            visited.add((r, c))

            # Destination reached
            if r == n - 1 and c == n - 1:
                return time

            # Explore four directions
            for dr, dc in directions:
                nr = r + dr
                nc = c + dc

                if 0 <= nr < n and 0 <= nc < n:
                    if (nr, nc) not in visited:
                        new_time = max(time, grid[nr][nc])
                        heapq.heappush(heap, (new_time, nr, nc))

        return -1
