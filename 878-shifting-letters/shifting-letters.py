class Solution:
    def shiftingLetters(self, s: str, shifts: list[int]) -> str:
        n = len(s)
        total = 0
        result = []
        for i in range(n - 1, -1, -1):
            total = (total + shifts[i]) % 26
            result.append(chr((ord(s[i]) - ord('a') + total) % 26 + ord('a')))
        return ''.join(reversed(result))