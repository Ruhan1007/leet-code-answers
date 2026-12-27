class Solution:
    def flipgame(self, fronts: list[int], backs: list[int]) -> int:
        same = set()
        for f, b in zip(fronts, backs):
            if f == b:
                same.add(f)
        
        result = float('inf')
        for f, b in zip(fronts, backs):
            if f not in same:
                result = min(result, f)
            if b not in same:
                result = min(result, b)
        
        return 0 if result == float('inf') else result