class Solution:
    def numFactoredBinaryTrees(self, arr: list[int]) -> int:
        MOD = 10**9 + 7
        arr.sort()
        dp = {}
        total = 0
        for i, x in enumerate(arr):
            count = 1
            for j in range(i):
                if x % arr[j] == 0:
                    partner = x // arr[j]
                    if partner in dp:
                        count += dp[arr[j]] * dp[partner]
            dp[x] = count % MOD
            total = (total + dp[x]) % MOD
        return total