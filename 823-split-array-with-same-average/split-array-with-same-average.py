
class Solution:
    def splitArraySameAverage(self, nums: List[int]) -> bool:
        n = len(nums)
        total = sum(nums)

        # Check whether a valid subset size is possible
        possible = [k for k in range(1, n // 2 + 1)
                    if total * k % n == 0]

        if not possible:
            return False

        # Normalize values to avoid fractional sums
        nums = [x * n - total for x in nums]

        dp = [set() for _ in range(n // 2 + 1)]
        dp[0].add(0)

        for num in nums:
            for k in range(n // 2, 0, -1):
                for s in dp[k - 1]:
                    dp[k].add(s + num)

        for k in possible:
            if 0 in dp[k]:
                return True

        return False
