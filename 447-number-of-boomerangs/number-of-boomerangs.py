class Solution:
    def numberOfBoomerangs(self, points: List[List[int]]) -> int:
        result = 0

        for x1, y1 in points:
            distances = {}

            for x2, y2 in points:
                dx = x1 - x2
                dy = y1 - y2
                dist = dx * dx + dy * dy

                distances[dist] = distances.get(dist, 0) + 1

            for count in distances.values():
                result += count * (count - 1)

        return result