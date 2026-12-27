class Solution:
    def largestSumOfAverages(self, nums: list[int], k: int) -> float:
        n = len(nums)
        prefix = [0] * (n + 1)
        for i in range(n):
            prefix[i + 1] = prefix[i] + nums[i]
        
        dp = [[0.0] * (n + 1) for _ in range(k + 1)]
        for i in range(1, n + 1):
            dp[1][i] = prefix[i] / i
        
        for parts in range(2, k + 1):
            for i in range(parts, n + 1):
                for j in range(parts - 1, i):
                    dp[parts][i] = max(dp[parts][i], dp[parts - 1][j] + (prefix[i] - prefix[j]) / (i - j))
        
        return dp[k][n]