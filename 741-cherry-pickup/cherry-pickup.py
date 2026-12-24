class Solution:
    def cherryPickup(self, grid):
        n = len(grid)
        NEG = float('-inf')
        
        # dp[r1][r2] for current step k
        dp = [[NEG] * n for _ in range(n)]
        dp[0][0] = grid[0][0]
        
        for k in range(1, 2 * n - 1):
            new_dp = [[NEG] * n for _ in range(n)]
            for r1 in range(n):
                c1 = k - r1
                if c1 < 0 or c1 >= n or grid[r1][c1] == -1:
                    continue
                for r2 in range(n):
                    c2 = k - r2
                    if c2 < 0 or c2 >= n or grid[r2][c2] == -1:
                        continue
                    # cherries picked at this step
                    cherries = grid[r1][c1] + (grid[r2][c2] if (r1 != r2 or c1 != c2) else 0)
                    # best previous state
                    best = NEG
                    for pr1 in (r1 - 1, r1):
                        if pr1 < 0 or pr1 >= n:
                            continue
                        for pr2 in (r2 - 1, r2):
                            if pr2 < 0 or pr2 >= n:
                                continue
                            best = max(best, dp[pr1][pr2])
                    if best != NEG:
                        new_dp[r1][r2] = best + cherries
            dp = new_dp
        
        return max(0, dp[n-1][n-1])