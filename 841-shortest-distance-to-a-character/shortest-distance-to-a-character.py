class Solution:
    def shortestToChar(self, s: str, c: str) -> list[int]:
        n = len(s)
        result = [n] * n
        last = -n
        for i in range(n):
            if s[i] == c:
                last = i
            result[i] = i - last
        last = 2 * n
        for i in range(n - 1, -1, -1):
            if s[i] == c:
                last = i
            result[i] = min(result[i], last - i)
        return result