class Solution:
    def minimumPrefixLength(self, nums: list[int]) -> int:
        last_bad = -1
        for i in range(len(nums) - 1):
            if nums[i] >= nums[i + 1]:
                last_bad = i
        return last_bad + 1