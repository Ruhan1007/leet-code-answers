class Solution:
    def numPermsDISequence(self, s: str) -> int:
        MOD = 10**9 + 7
        dp = [1]

        for ch in s:
            n = len(dp) + 1
            new = [0] * n

            if ch == 'I':
                prefix = 0
                for j in range(n):
                    if j > 0:
                        prefix = (prefix + dp[j - 1]) % MOD
                    new[j] = prefix
            else:
                suffix = 0
                for j in range(n - 1, -1, -1):
                    if j < len(dp):
                        suffix = (suffix + dp[j]) % MOD
                    new[j] = suffix

            dp = new

        return sum(dp) % MOD