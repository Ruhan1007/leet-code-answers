class Solution:
    def champagneTower(self, poured: int, query_row: int, query_glass: int) -> float:
        dp = [0.0] * (query_row + 2)
        dp[0] = float(poured)
        
        for row in range(query_row):
            next_dp = [0.0] * (query_row + 2)
            for j in range(row + 1):
                excess = (dp[j] - 1.0) / 2.0
                if excess > 0:
                    next_dp[j] += excess
                    next_dp[j + 1] += excess
            dp = next_dp
        
        return min(1.0, dp[query_glass])