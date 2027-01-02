class Solution:
    def minDeletionSize(self, strs: list[str]) -> int:
        n = len(strs)
        m = len(strs[0])
        ordered = [False] * (n - 1)
        deletions = 0

        for c in range(m):
            delete = False
            for i in range(n - 1):
                if not ordered[i] and strs[i][c] > strs[i + 1][c]:
                    delete = True
                    break

            if delete:
                deletions += 1
                continue

            for i in range(n - 1):
                if not ordered[i] and strs[i][c] < strs[i + 1][c]:
                    ordered[i] = True

        return deletions