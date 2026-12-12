class Solution:
    def findRotateSteps(self, ring, key):
        n = len(ring)

        @lru_cache(None)
        def dp(i, pos):
            if i == len(key):
                return 0

            ans = float('inf')

            for j in range(n):
                if ring[j] == key[i]:
                    dist = abs(j - pos)
                    steps = min(dist, n - dist)
                    ans = min(ans, steps + 1 + dp(i + 1, j))

            return ans

        return dp(0, 0)