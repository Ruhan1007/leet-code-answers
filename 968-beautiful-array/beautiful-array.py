class Solution:
    def beautifulArray(self, n: int) -> list[int]:
        result = [1]
        while len(result) < n:
            result = [x * 2 - 1 for x in result] + [x * 2 for x in result]
        return [x for x in result if x <= n]