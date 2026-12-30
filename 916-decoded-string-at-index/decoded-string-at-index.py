class Solution:
    def decodeAtIndex(self, s: str, k: int) -> str:
        total = 0
        for ch in s:
            if ch.isdigit():
                total *= int(ch)
            else:
                total += 1

        for ch in reversed(s):
            if ch.isdigit():
                total //= int(ch)
                k = (k - 1) % total + 1
            else:
                if k == total:
                    return ch
                total -= 1

        return ""