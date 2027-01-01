class Solution:
    def minFlipsMonoIncr(self, s: str) -> int:
        ones = 0
        flips = 0

        for ch in s:
            if ch == '1':
                ones += 1
            else:
                flips = min(ones, flips + 1)

        return flips