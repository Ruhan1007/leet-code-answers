class Solution:
    def orderOfLargestPlusSign(self, n: int, mines: List[List[int]]) -> int:

        # Initialize grid with all 1s
        grid = [[1] * n for _ in range(n)]

        # Mark mines as 0
        for r, c in mines:
            grid[r][c] = 0

        # DP array
        dp = [[0] * n for _ in range(n)]

        ans = 0

        for r in range(n):

            # Left to right
            count = 0
            for c in range(n):
                count = count + 1 if grid[r][c] == 1 else 0
                dp[r][c] = count

            # Right to left
            count = 0
            for c in range(n - 1, -1, -1):
                count = count + 1 if grid[r][c] == 1 else 0
                dp[r][c] = min(dp[r][c], count)

        for c in range(n):

            # Top to bottom
            count = 0
            for r in range(n):
                count = count + 1 if grid[r][c] == 1 else 0
                dp[r][c] = min(dp[r][c], count)

            # Bottom to top
            count = 0
            for r in range(n - 1, -1, -1):
                count = count + 1 if grid[r][c] == 1 else 0
                dp[r][c] = min(dp[r][c], count)

                ans = max(ans, dp[r][c])

        return ans
