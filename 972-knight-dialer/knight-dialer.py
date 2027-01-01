class Solution:
    def knightDialer(self, n: int) -> int:
        MOD = 10**9 + 7
        moves = [
            [4, 6],
            [6, 8],
            [7, 9],
            [4, 8],
            [0, 3, 9],
            [],
            [0, 1, 7],
            [2, 6],
            [1, 3],
            [2, 4],
        ]

        dp = [1] * 10

        for _ in range(n - 1):
            ndp = [0] * 10
            for digit in range(10):
                for nxt in moves[digit]:
                    ndp[nxt] = (ndp[nxt] + dp[digit]) % MOD
            dp = ndp

        return sum(dp) % MOD