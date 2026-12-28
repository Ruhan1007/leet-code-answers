class Solution:
    def kSimilarity(self, s1: str, s2: str) -> int:
        from collections import deque
        
        def neighbors(s):
            arr = list(s)
            i = 0
            while arr[i] == s2[i]:
                i += 1
            for j in range(i + 1, len(arr)):
                if arr[j] == s2[i] and arr[j] != s2[j]:
                    arr[i], arr[j] = arr[j], arr[i]
                    yield ''.join(arr)
                    arr[i], arr[j] = arr[j], arr[i]
        
        queue = deque([(s1, 0)])
        visited = {s1}
        while queue:
            curr, steps = queue.popleft()
            if curr == s2:
                return steps
            for nxt in neighbors(curr):
                if nxt not in visited:
                    visited.add(nxt)
                    queue.append((nxt, steps + 1))
        return -1