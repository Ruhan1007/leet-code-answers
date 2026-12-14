class Solution:
    def findUnsortedSubarray(self, nums):
        s = sorted(nums)
        l = 0
        r = len(nums) - 1
        while l < len(nums) and nums[l] == s[l]:
            l += 1
        while r > l and nums[r] == s[r]:
            r -= 1
        return r - l + 1 if l < r else 0
