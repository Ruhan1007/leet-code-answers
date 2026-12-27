class Solution:
    def uniqueLetterString(self, s: str) -> int:
        index = {chr(i): [] for i in range(65, 91)}
        for i, ch in enumerate(s):
            index[ch].append(i)
        result = 0
        for positions in index.values():
            positions = [-1] + positions + [len(s)]
            for i in range(1, len(positions) - 1):
                result += (positions[i] - positions[i - 1]) * (positions[i + 1] - positions[i])
        return result