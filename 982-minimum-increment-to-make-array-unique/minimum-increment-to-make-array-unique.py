class Solution:
    def minIncrementForUnique(self, nums: list[int]) -> int:
        nums.sort()
        moves = 0
        prev = -1

        for x in nums:
            if x <= prev:
                moves += prev + 1 - x
                prev += 1
            else:
                prev = x

        return moves