
class Solution:
    def smallestRange(self, nums: List[List[int]]) -> List[int]:
        heap = []
        max_val = float('-inf')

        for i in range(len(nums)):
            heapq.heappush(heap, (nums[i][0], i, 0))
            max_val = max(max_val, nums[i][0])

        best = [float('-inf'), float('inf')]

        while len(heap) == len(nums):
            min_val, i, j = heapq.heappop(heap)

            if max_val - min_val < best[1] - best[0]:
                best = [min_val, max_val]

            if j + 1 < len(nums[i]):
                next_val = nums[i][j + 1]
                max_val = max(max_val, next_val)
                heapq.heappush(heap, (next_val, i, j + 1))

        return best
