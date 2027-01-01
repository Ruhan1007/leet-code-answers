class Solution:
    def snakesAndLadders(self, board: list[list[int]]) -> int:
        n = len(board)
        total = n * n

        def destination(label: int) -> int:
            idx = label - 1
            row_from_bottom = idx // n
            col = idx % n
            if row_from_bottom % 2 == 1:
                col = n - 1 - col
            row = n - 1 - row_from_bottom
            val = board[row][col]
            return val if val != -1 else label

        queue = [(1, 0)]
        visited = [False] * (total + 1)
        visited[1] = True
        head = 0

        while head < len(queue):
            curr, moves = queue[head]
            head += 1

            for nxt in range(curr + 1, min(curr + 6, total) + 1):
                dest = destination(nxt)
                if dest == total:
                    return moves + 1
                if not visited[dest]:
                    visited[dest] = True
                    queue.append((dest, moves + 1))

        return -1