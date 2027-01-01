class Solution:
    def shortestSuperstring(self, words: list[str]) -> str:
        n = len(words)

        overlap = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                max_k = min(len(words[i]), len(words[j]))
                for k in range(max_k, 0, -1):
                    if words[i][-k:] == words[j][:k]:
                        overlap[i][j] = k
                        break

        full = (1 << n) - 1
        INF = float("inf")
        dp = [[INF] * n for _ in range(1 << n)]
        parent = [[-1] * n for _ in range(1 << n)]

        for i in range(n):
            dp[1 << i][i] = len(words[i])

        for mask in range(1 << n):
            for last in range(n):
                if dp[mask][last] == INF:
                    continue
                for nxt in range(n):
                    if mask & (1 << nxt):
                        continue
                    new_mask = mask | (1 << nxt)
                    new_len = dp[mask][last] + len(words[nxt]) - overlap[last][nxt]
                    if new_len < dp[new_mask][nxt]:
                        dp[new_mask][nxt] = new_len
                        parent[new_mask][nxt] = last

        best_last = min(range(n), key=lambda i: dp[full][i])

        order = []
        mask = full
        last = best_last
        while last != -1:
            order.append(last)
            prev = parent[mask][last]
            mask ^= 1 << last
            last = prev

        order.reverse()

        result = words[order[0]]
        for i in range(1, len(order)):
            prev = order[i - 1]
            cur = order[i]
            result += words[cur][overlap[prev][cur]:]

        return result