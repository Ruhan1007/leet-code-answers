class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1
        
        covered = [False] * n
        cur = 0
        for i in range(n):
            cur += diff[i]
            if cur > 0:
                covered[i] = True
        
        count = 0
        i = 0
        while i < n:
            if not covered[i]:
                pos = min(n - 1, i + 1)
                count += 1
                left = max(0, pos - 1)
                right = min(n - 1, pos + 1)
                for j in range(left, right + 1):
                    covered[j] = True
                i = right + 1
            else:
                i += 1
        
        return count