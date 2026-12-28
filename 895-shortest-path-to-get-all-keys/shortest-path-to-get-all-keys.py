from collections import deque

class Solution:
    def shortestPathAllKeys(self, grid: list[str]) -> int:
        m, n = len(grid), len(grid[0])
        start = None
        total_keys = 0
        
        for i in range(m):
            for j in range(n):
                if grid[i][j] == '@':
                    start = (i, j)
                elif 'a' <= grid[i][j] <= 'f':
                    total_keys += 1
        
        target_mask = (1 << total_keys) - 1
        queue = deque([(start[0], start[1], 0, 0)])
        visited = {(start[0], start[1], 0)}
        
        while queue:
            r, c, mask, dist = queue.popleft()
            if mask == target_mask:
                return dist
            
            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] != '#':
                    ch = grid[nr][nc]
                    if 'A' <= ch <= 'F':
                        key = ord(ch) - ord('A')
                        if not (mask & (1 << key)):
                            continue
                        new_mask = mask
                    elif 'a' <= ch <= 'f':
                        key = ord(ch) - ord('a')
                        new_mask = mask | (1 << key)
                    else:
                        new_mask = mask
                    
                    state = (nr, nc, new_mask)
                    if state not in visited:
                        visited.add(state)
                        queue.append((nr, nc, new_mask, dist + 1))
        
        return -1