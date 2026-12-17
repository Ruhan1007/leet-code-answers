class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        l = [1] + [2] * (n - 1)
        r = l[::-1]

        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                l[i] = l[i - 1] + 1

        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                r[i] = r[i + 1] + 1

        ans = max(l[n - 2], r[1]) + 1

        for i in range(1, n - 1):
            d, m = divmod(nums[i + 1] - nums[i - 1], 2)
            c = max(l[i - 1], r[i + 1]) + 1

            if not m:
                a = l[i - 1] if i > 1 and nums[i - 1] - nums[i - 2] == d else 1
                b = r[i + 1] if i + 2 < n and nums[i + 2] - nums[i + 1] == d else 1
                c = max(c, a + b + 1)

            ans = max(ans, c)

        return ans
