class Solution:
    def removeStones(self, stones: list[list[int]]) -> int:
        parent = {}
        
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        
        def union(a, b):
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb
        
        for x, y in stones:
            if x not in parent:
                parent[x] = x
            y_key = y + 10001
            if y_key not in parent:
                parent[y_key] = y_key
            union(x, y_key)
        
        components = set()
        for x, y in stones:
            components.add(find(x))
        
        return len(stones) - len(components)