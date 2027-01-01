class Solution:
    def smallestRangeII(self, nums: list[int], k: int) -> int:
        nums.sort()
        n = len(nums)
        ans = nums[-1] - nums[0]

        for i in range(n - 1):
            low = min(nums[0] + k, nums[i + 1] - k)
            high = max(nums[i] + k, nums[-1] - k)
            ans = min(ans, high - low)

        return ans