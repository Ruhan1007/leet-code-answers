class Solution:
    def isIdealPermutation(self, nums: List[int]) -> bool:
        min_suffix = float('inf')

        for i in range(len(nums) - 1, 1, -1):
            min_suffix = min(min_suffix, nums[i])

            if nums[i - 2] > min_suffix:
                return False

        return True