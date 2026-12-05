class Solution:
    def pathExistenceQueries(self, n: int, nums: List[int], maxDiff: int, queries: List[List[int]]) -> List[int]:
        arr = sorted((nums[i], i) for i in range(n))

        pos = [0] * n
        for i, (val, idx) in enumerate(arr):
            pos[idx] = i

        vals = [x[0] for x in arr]

        component = [0] * n
        comp = 0

        for i in range(1, n):
            if vals[i] - vals[i - 1] > maxDiff:
                comp += 1
            component[i] = comp

        nxt = [0] * n
        j = 0

        for i in range(n):
            j = max(j, i)
            while j + 1 < n and vals[j + 1] - vals[i] <= maxDiff:
                j += 1
            nxt[i] = j

        LOG = n.bit_length()
        up = [nxt]

        for k in range(1, LOG):
            prev = up[-1]
            up.append([prev[prev[i]] for i in range(n)])

        ans = []

        for u, v in queries:
            a, b = sorted((pos[u], pos[v]))

            if a == b:
                ans.append(0)
            elif component[a] != component[b]:
                ans.append(-1)
            else:
                steps = 0
                cur = a

                for k in range(LOG - 1, -1, -1):
                    if up[k][cur] < b and up[k][cur] > cur:
                        cur = up[k][cur]
                        steps += 1 << k

                ans.append(steps + 1)

        return ans