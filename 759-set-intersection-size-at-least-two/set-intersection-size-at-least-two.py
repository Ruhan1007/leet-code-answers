class Solution:
    def intersectionSizeTwo(self, intervals: List[List[int]]) -> int:

        # Sort by ending point in ascending order.
        # If ending points are equal, sort starting points descending.
        intervals.sort(key=lambda x: (x[1], -x[0]))

        a = -1
        b = -1
        ans = 0

        for start, end in intervals:

            if start > b:
                # No selected numbers are inside the interval
                a = end - 1
                b = end
                ans += 2

            elif start > a:
                # Only one selected number is inside the interval
                a = b
                b = end
                ans += 1

        return ans
