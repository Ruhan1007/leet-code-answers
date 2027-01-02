class Solution:
    def leastOpsExpressTarget(self, x: int, target: int) -> int:
        memo = {}

        def dp(n: int) -> int:
            if n == 0:
                return 0
            if n < x:
                return min(2 * n - 1, 2 * (x - n))
            if n in memo:
                return memo[n]

            p = 1
            k = 0
            while p * x <= n:
                p *= x
                k += 1

            if n == p:
                res = k - 1 if k >= 1 else 0
                memo[n] = res
                return res

            res = k + dp(n - p)
            rem = p * x - n
            if rem < n:
                res = min(res, k + 1 + dp(rem))

            memo[n] = res
            return res

        return dp(target)