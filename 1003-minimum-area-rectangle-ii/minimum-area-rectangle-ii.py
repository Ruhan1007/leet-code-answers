class Solution:
    def minAreaFreeRect(self, points: list[list[int]]) -> float:
        groups = {}
        n = len(points)

        for i in range(n):
            x1, y1 = points[i]
            for j in range(i + 1, n):
                x2, y2 = points[j]
                key = (
                    x1 + x2,
                    y1 + y2,
                    (x1 - x2) * (x1 - x2) + (y1 - y2) * (y1 - y2),
                )
                if key not in groups:
                    groups[key] = []
                groups[key].append((x2 - x1, y2 - y1))

        ans = float("inf")

        for vectors in groups.values():
            m = len(vectors)
            if m < 2:
                continue

            for i in range(m):
                dx1, dy1 = vectors[i]
                for j in range(i + 1, m):
                    dx2, dy2 = vectors[j]
                    area = abs(dx1 * dy2 - dy1 * dx2) / 2.0
                    if 0 < area < ans:
                        ans = area

        return 0.0 if ans == float("inf") else ans