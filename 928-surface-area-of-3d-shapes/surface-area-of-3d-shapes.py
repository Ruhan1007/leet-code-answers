class Solution:
    def surfaceArea(self, grid: list[list[int]]) -> int:
        n = len(grid)
        area = 0

        for i in range(n):
            for j in range(n):
                v = grid[i][j]
                if v > 0:
                    area += 2

                    up = grid[i - 1][j] if i > 0 else 0
                    down = grid[i + 1][j] if i < n - 1 else 0
                    left = grid[i][j - 1] if j > 0 else 0
                    right = grid[i][j + 1] if j < n - 1 else 0

                    area += max(0, v - up)
                    area += max(0, v - down)
                    area += max(0, v - left)
                    area += max(0, v - right)

        return area