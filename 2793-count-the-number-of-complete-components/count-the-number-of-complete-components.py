class Solution:
    def countCompleteComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = [[] for _ in range(n)]

        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        visited = [False] * n
        ans = 0

        for i in range(n):
            if not visited[i]:
                stack = [i]
                visited[i] = True
                nodes = 0
                degree_sum = 0

                while stack:
                    node = stack.pop()
                    nodes += 1
                    degree_sum += len(graph[node])

                    for neighbor in graph[node]:
                        if not visited[neighbor]:
                            visited[neighbor] = True
                            stack.append(neighbor)

                if degree_sum == nodes * (nodes - 1):
                    ans += 1

        return ans