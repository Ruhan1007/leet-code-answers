class Solution:
    def minAreaRect(self, points: list[list[int]]) -> int:
        from collections import defaultdict

        columns = defaultdict(list)
        for x, y in points:
            columns[x].append(y)

        last_x = {}
        best = float("inf")

        for x in sorted(columns):
            ys = sorted(columns[x])
            for i in range(len(ys)):
                for j in range(i + 1, len(ys)):
                    key = (ys[i], ys[j])
                    if key in last_x:
                        area = (x - last_x[key]) * (ys[j] - ys[i])
                        if area < best:
                            best = area
                    last_x[key] = x

        return 0 if best == float("inf") else best