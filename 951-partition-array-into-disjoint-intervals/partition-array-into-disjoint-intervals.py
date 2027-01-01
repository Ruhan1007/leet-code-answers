class Solution:
    def partitionDisjoint(self, nums: list[int]) -> int:
        n = len(nums)
        suffix_min = [0] * n
        suffix_min[-1] = nums[-1]
        for i in range(n - 2, -1, -1):
            suffix_min[i] = min(nums[i], suffix_min[i + 1])

        prefix_max = nums[0]
        for i in range(n - 1):
            if prefix_max <= suffix_min[i + 1]:
                return i + 1
            prefix_max = max(prefix_max, nums[i + 1])

        return n - 1