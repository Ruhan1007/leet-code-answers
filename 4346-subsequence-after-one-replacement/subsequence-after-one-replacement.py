class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        if n > m:
            return False

        left = [-2] * (n + 1)
        left[0] = -1

        j = 0
        for i in range(m):
            if j < n and s[j] == t[i]:
                j += 1
                left[j] = i

        if j == n:
            return True

        right = [-1] * (n + 1)
        right[n] = m

        j = n - 1
        for i in range(m - 1, -1, -1):
            if j >= 0 and s[j] == t[i]:
                right[j] = i
                j -= 1

        for i in range(n):
            if left[i] != -2 and right[i + 1] != -1:
                if left[i] + 1 < right[i + 1]:
                    return True

        return False