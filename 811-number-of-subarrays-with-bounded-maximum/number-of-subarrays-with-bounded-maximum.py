class Solution:
    def numSubarrayBoundedMax(self, nums: list[int], left: int, right: int) -> int:
        def count_at_most(bound: int) -> int:
            result = 0
            current = 0
            for num in nums:
                if num <= bound:
                    current += 1
                else:
                    current = 0
                result += current
            return result
        
        return count_at_most(right) - count_at_most(left - 1)