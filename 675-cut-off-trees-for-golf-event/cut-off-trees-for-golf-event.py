class Solution:
    def cutOffTree(self, forest: List[List[int]]) -> int:
        from collections import deque
        m, n = len(forest), len(forest[0])
        trees = sorted((forest[i][j], i, j) for i in range(m) for j in range(n) if forest[i][j] > 1)
        sr = sc = steps = 0

        for _, tr, tc in trees:
            q = deque([(sr, sc, 0)])
            seen = {(sr, sc)}
            found = False

            while q:
                r, c, d = q.popleft()
                if (r, c) == (tr, tc):
                    steps += d
                    sr, sc = tr, tc
                    forest[tr][tc] = 1
                    found = True
                    break

                for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                    if 0 <= nr < m and 0 <= nc < n and forest[nr][nc] > 0 and (nr, nc) not in seen:
                        seen.add((nr, nc))
                        q.append((nr, nc, d + 1))

            if not found:
                return -1

        return steps
