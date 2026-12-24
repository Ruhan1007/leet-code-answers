class Solution:
    def deleteAndEarn(self, nums):
        max_val = max(nums)
        points = [0] * (max_val + 1)
        for x in nums:
            points[x] += x  # count * value

        # DP: dp[i] = best using values 0..i
        # Use two variables to save space
        prev2 = 0  # dp[i-2]
        prev1 = 0  # dp[i-1]
        for i in range(1, max_val + 1):
            cur = max(prev1, prev2 + points[i])
            prev2, prev1 = prev1, cur

        return prev1