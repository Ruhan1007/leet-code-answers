class Solution:
    def racecar(self, target: int) -> int:
        dp = [0] * (target + 1)
        for i in range(1, target + 1):
            k = i.bit_length()
            if i == (1 << k) - 1:
                dp[i] = k
            else:
                dp[i] = k + 1 + dp[(1 << k) - 1 - i]
                for j in range(k - 1):
                    dp[i] = min(dp[i], k + j + 1 + dp[i - (1 << (k - 1)) + (1 << j)])
        return dp[target]