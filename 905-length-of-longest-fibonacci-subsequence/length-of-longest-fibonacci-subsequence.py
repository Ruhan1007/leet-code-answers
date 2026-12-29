class Solution:
    def lenLongestFibSubseq(self, arr: list[int]) -> int:
        n = len(arr)
        index = {v: i for i, v in enumerate(arr)}
        dp = {}
        max_len = 0

        for j in range(n):
            for i in range(j):
                val = arr[j] - arr[i]
                if val in index and index[val] < i:
                    k = index[val]
                    dp[(i, j)] = dp.get((k, i), 2) + 1
                    max_len = max(max_len, dp[(i, j)])

        return max_len if max_len >= 3 else 0