
from collections import defaultdict, deque

class Solution:
    def distanceK(self, root, target, k):
        graph = defaultdict(list)

        def build(node, parent):
            if not node:
                return

            if parent:
                graph[node].append(parent)
                graph[parent].append(node)

            build(node.left, node)
            build(node.right, node)

        build(root, None)

        q = deque([(target, 0)])
        visited = {target}

        while q:
            node, dist = q.popleft()

            if dist == k:
                result = [node.val]
                result.extend(n.val for n, d in q if d == k)
                return result

            for neighbor in graph[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    q.append((neighbor, dist + 1))

        return []
