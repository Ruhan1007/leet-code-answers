
class Solution:
    def scheduleCourse(self, courses: List[List[int]]) -> int:
        courses.sort(key=lambda x: x[1])
        max_heap = []
        total = 0

        for duration, lastDay in courses:
            total += duration
            heapq.heappush(max_heap, -duration)

            if total > lastDay:
                total += heapq.heappop(max_heap)

        return len(max_heap)
