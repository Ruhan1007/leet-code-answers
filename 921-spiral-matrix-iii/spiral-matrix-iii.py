class Solution:
    def spiralMatrixIII(self, rows: int, cols: int, rStart: int, cStart: int) -> list[list[int]]:
        result = [[rStart, cStart]]
        r, c = rStart, cStart
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        d = 0
        steps = 1

        while len(result) < rows * cols:
            for _ in range(2):
                dr, dc = directions[d]
                for _ in range(steps):
                    r += dr
                    c += dc
                    if 0 <= r < rows and 0 <= c < cols:
                        result.append([r, c])
                d = (d + 1) % 4
            steps += 1

        return result