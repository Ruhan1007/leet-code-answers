class Solution:
    def largestIsland(self, grid: List[List[int]]) -> int:
        n = len(grid)

        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        island_id = [[0] * n for _ in range(n)]
        area = [0]

        def dfs(r, c, idx):
            stack = [(r, c)]
            island_id[r][c] = idx
            count = 0

            while stack:
                x, y = stack.pop()
                count += 1

                for dx, dy in directions:
                    nx, ny = x + dx, y + dy

                    if (0 <= nx < n and 0 <= ny < n
                        and grid[nx][ny] == 1
                        and island_id[nx][ny] == 0):

                        island_id[nx][ny] = idx
                        stack.append((nx, ny))

            return count

        # Step 1: Find and label all islands
        ans = 0
        idx = 1

        for i in range(n):
            for j in range(n):
                if grid[i][j] == 1 and island_id[i][j] == 0:
                    size = dfs(i, j, idx)
                    area.append(size)

                    ans = max(ans, size)
                    idx += 1

        # Step 2: Try flipping every 0
        for i in range(n):
            for j in range(n):
                if grid[i][j] == 0:
                    seen = set()
                    new_size = 1

                    for dx, dy in directions:
                        nx, ny = i + dx, j + dy

                        if 0 <= nx < n and 0 <= ny < n:
                            neighbor_id = island_id[nx][ny]

                            if neighbor_id not in seen:
                                seen.add(neighbor_id)
                                new_size += area[neighbor_id]

                    ans = max(ans, new_size)

        return ans
