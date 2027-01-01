class Solution:
    def largestComponentSize(self, nums: list[int]) -> int:
        n = len(nums)
        parent = list(range(n))
        size = [1] * n

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a, b):
            ra, rb = find(a), find(b)
            if ra == rb:
                return
            if size[ra] < size[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            size[ra] += size[rb]

        max_val = max(nums)
        spf = list(range(max_val + 1))
        if max_val >= 1:
            spf[1] = 1

        i = 2
        while i * i <= max_val:
            if spf[i] == i:
                for j in range(i * i, max_val + 1, i):
                    if spf[j] == j:
                        spf[j] = i
            i += 1

        prime_to_index = {}

        for idx, value in enumerate(nums):
            x = value
            while x > 1:
                p = spf[x]
                if p in prime_to_index:
                    union(idx, prime_to_index[p])
                else:
                    prime_to_index[p] = idx
                while x % p == 0:
                    x //= p

        return max(size[find(i)] for i in range(n))