class Solution:
    def binaryGap(self, n: int) -> int:
        s = bin(n)[2:]
        last = -1
        max_dist = 0
        for i, ch in enumerate(s):
            if ch == '1':
                if last != -1:
                    max_dist = max(max_dist, i - last)
                last = i
        return max_dist