class Solution:
    def isAlienSorted(self, words: list[str], order: str) -> bool:
        rank = {ch: i for i, ch in enumerate(order)}

        for i in range(len(words) - 1):
            a, b = words[i], words[i + 1]
            j = 0

            while j < len(a) and j < len(b) and a[j] == b[j]:
                j += 1

            if j == len(a):
                continue

            if j == len(b):
                return False

            if rank[a[j]] > rank[b[j]]:
                return False

        return True