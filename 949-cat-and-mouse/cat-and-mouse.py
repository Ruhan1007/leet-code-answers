from collections import deque

class Solution:
    def catMouseGame(self, graph: list[list[int]]) -> int:
        n = len(graph)
        result = [[[0, 0] for _ in range(n)] for _ in range(n)]
        degree = [[[0, 0] for _ in range(n)] for _ in range(n)]

        for m in range(n):
            for c in range(1, n):
                degree[m][c][0] = len(graph[m])
                degree[m][c][1] = sum(1 for v in graph[c] if v != 0)

        queue = deque()

        for c in range(1, n):
            for turn in range(2):
                result[0][c][turn] = 1
                queue.append((0, c, turn))

        for m in range(1, n):
            for turn in range(2):
                result[m][m][turn] = 2
                queue.append((m, m, turn))

        while queue:
            m, c, turn = queue.popleft()
            winner = result[m][c][turn]

            if turn == 0:
                predecessors = [(m, pc, 1) for pc in graph[c] if pc != 0]
            else:
                predecessors = [(pm, c, 0) for pm in graph[m]]

            for pm, pc, pturn in predecessors:
                if result[pm][pc][pturn] != 0:
                    continue

                mover_winner = pturn + 1

                if winner == mover_winner:
                    result[pm][pc][pturn] = winner
                    queue.append((pm, pc, pturn))
                else:
                    degree[pm][pc][pturn] -= 1
                    if degree[pm][pc][pturn] == 0:
                        result[pm][pc][pturn] = winner
                        queue.append((pm, pc, pturn))

        return result[1][2][0]