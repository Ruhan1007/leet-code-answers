class Solution:
    def repeatedNTimes(self, nums: list[int]) -> int:
        count = {}
        for x in nums:
            count[x] = count.get(x, 0) + 1
            if count[x] == len(nums) // 2:
                return x
        return -1