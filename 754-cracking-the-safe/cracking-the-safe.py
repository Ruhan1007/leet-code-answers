class Solution:
    def crackSafe(self, n: int, k: int) -> str:

        visited = set()
        result = []

        def dfs(node):
            for i in range(k):
                edge = node + str(i)

                if edge not in visited:
                    visited.add(edge)

                    dfs(edge[1:])
                    result.append(str(i))

        start = "0" * (n - 1)

        dfs(start)

        return "".join(result) + start
