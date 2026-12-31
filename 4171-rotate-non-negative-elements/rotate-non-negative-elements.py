class Solution:
    def rotateElements(self, nums: list[int], k: int) -> list[int]:
        values = [x for x in nums if x >= 0]
        if not values:
            return nums[:]

        k %= len(values)
        rotated = values[k:] + values[:k]

        result = nums[:]
        index = 0
        for i, x in enumerate(nums):
            if x >= 0:
                result[i] = rotated[index]
                index += 1

        return result

    def rotateNonNegative(self, nums: list[int], k: int) -> list[int]:
        return self.rotateElements(nums, k)

    def rotateNonNegativeElements(self, nums: list[int], k: int) -> list[int]:
        return self.rotateElements(nums, k)