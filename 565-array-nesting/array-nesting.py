class Solution:
    def arrayNesting(self, nums: List[int]) -> int:
        visited = set()
        result = 0

        for i in range(len(nums)):
            if i not in visited:
                count = 0
                j = i

                while j not in visited:
                    visited.add(j)
                    count += 1
                    j = nums[j]

                result = max(result, count)

        return result