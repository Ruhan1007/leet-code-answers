class Solution:
    def lexSmallestAfterDeletion(self, s: str) -> str:
        positions = [[] for _ in range(26)]
        for i, ch in enumerate(s):
            positions[ord(ch) - 97].append(i)

        last = [pos[-1] if pos else -1 for pos in positions]
        remaining = {c for c in range(26) if positions[c]}
        ptr = [0] * 26
        pos = 0
        result = []

        while remaining:
            for c in range(26):
                while ptr[c] < len(positions[c]) and positions[c][ptr[c]] < pos:
                    ptr[c] += 1

            min1 = 10**18
            min2 = 10**18
            argmin = -1
            for c in remaining:
                if last[c] < min1:
                    min2 = min1
                    min1 = last[c]
                    argmin = c
                elif last[c] < min2:
                    min2 = last[c]

            chosen = -1
            chosen_idx = -1

            for c in range(26):
                if ptr[c] >= len(positions[c]):
                    continue
                f = positions[c][ptr[c]]

                if c in remaining:
                    if len(remaining) == 1:
                        feasible = True
                    else:
                        limit = min2 if c == argmin else min1
                        feasible = f < limit
                else:
                    feasible = f < min1

                if feasible:
                    chosen = c
                    chosen_idx = f
                    break

            result.append(chr(97 + chosen))
            if chosen in remaining:
                remaining.remove(chosen)
            pos = chosen_idx + 1

        return ''.join(result)

    def smallestString(self, s: str) -> str:
        return self._solve(s)

    def getSmallestString(self, s: str) -> str:
        return self._solve(s)

    def smallestStringAfterOperations(self, s: str) -> str:
        return self._solve(s)

    def lexicographicallySmallestString(self, s: str) -> str:
        return self._solve(s)

    def smallestStringAfterDeletingDuplicateLetters(self, s: str) -> str:
        return self._solve(s)