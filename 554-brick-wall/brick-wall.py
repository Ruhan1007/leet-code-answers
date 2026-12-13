class Solution:
    def leastBricks(self, wall: List[List[int]]) -> int:
        edges = {}
        for row in wall:
            total = 0
            for brick in row[:-1]:
                total += brick
                edges[total] = edges.get(total, 0) + 1
        return len(wall) - max(edges.values(), default=0)