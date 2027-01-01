class Solution:
    def threeSumMulti(self, arr: list[int], target: int) -> int:
        from collections import Counter

        MOD = 10**9 + 7
        count = Counter(arr)
        values = sorted(count)
        index = {v: i for i, v in enumerate(values)}
        ans = 0

        for i, a in enumerate(values):
            for j in range(i, len(values)):
                b = values[j]
                c = target - a - b
                if c not in count:
                    continue

                k = index[c]
                if k < j:
                    continue

                if a == b == c:
                    n = count[a]
                    ways = n * (n - 1) * (n - 2) // 6
                elif a == b:
                    n = count[a]
                    ways = n * (n - 1) // 2 * count[c]
                elif b == c:
                    n = count[b]
                    ways = count[a] * (n * (n - 1) // 2)
                else:
                    ways = count[a] * count[b] * count[c]

                ans = (ans + ways) % MOD

        return ans