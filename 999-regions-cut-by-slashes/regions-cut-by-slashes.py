class Solution:
    def regionsBySlashes(self, grid: list[str]) -> int:
        n = len(grid)
        size = n * 3
        expanded = [[0] * size for _ in range(size)]

        for i in range(n):
            for j in range(n):
                if grid[i][j] == '/':
                    expanded[i * 3][j * 3 + 2] = 1
                    expanded[i * 3 + 1][j * 3 + 1] = 1
                    expanded[i * 3 + 2][j * 3] = 1
                elif grid[i][j] == '\\':
                    expanded[i * 3][j * 3] = 1
                    expanded[i * 3 + 1][j * 3 + 1] = 1
                    expanded[i * 3 + 2][j * 3 + 2] = 1

        regions = 0
        for r in range(size):
            for c in range(size):
                if expanded[r][c] == 0:
                    regions += 1
                    stack = [(r, c)]
                    expanded[r][c] = 1
                    while stack:
                        x, y = stack.pop()
                        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                            nx, ny = x + dx, y + dy
                            if 0 <= nx < size and 0 <= ny < size and expanded[nx][ny] == 0:
                                expanded[nx][ny] = 1
                                stack.append((nx, ny))

        return regions