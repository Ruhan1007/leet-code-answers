from collections import deque

class Solution:
    def shortestPathLength(self, graph: list[list[int]]) -> int:
        n = len(graph)
        all_visited = (1 << n) - 1
        queue = deque()
        visited = set()
        
        for i in range(n):
            state = (1 << i, i)
            queue.append(state)
            visited.add(state)
        
        steps = 0
        while queue:
            for _ in range(len(queue)):
                mask, node = queue.popleft()
                if mask == all_visited:
                    return steps
                for neighbor in graph[node]:
                    new_mask = mask | (1 << neighbor)
                    new_state = (new_mask, neighbor)
                    if new_state not in visited:
                        visited.add(new_state)
                        queue.append(new_state)
            steps += 1
        
        return -1