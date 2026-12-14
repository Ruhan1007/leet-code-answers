class Solution:
    def validSquare(self, p1, p2, p3, p4):
        points = [p1, p2, p3, p4]
        dist = []
        for i in range(4):
            for j in range(i + 1, 4):
                dx = points[i][0] - points[j][0]
                dy = points[i][1] - points[j][1]
                dist.append(dx * dx + dy * dy)
        dist.sort()
        return dist[0] > 0 and dist[:4] == [dist[0]] * 4 and dist[4:] == [dist[0] * 2] * 2
