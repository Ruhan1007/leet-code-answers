class Solution:
    def findRightInterval(self, intervals: List[List[int]]) -> List[int]:
        starts = sorted((start, i) for i, (start, end) in enumerate(intervals))
        values = [start for start, i in starts]

        result = []

        for start, end in intervals:
            left = 0
            right = len(values) - 1
            ans = -1

            while left <= right:
                mid = (left + right) // 2

                if values[mid] >= end:
                    ans = starts[mid][1]
                    right = mid - 1
                else:
                    left = mid + 1

            result.append(ans)

        return result