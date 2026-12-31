class Solution:
    def nthSmallest(self, n: int, k: int) -> int:
        def comb(a, b):
            if b < 0 or b > a:
                return 0
            b = min(b, a - b)
            res = 1
            for i in range(1, b + 1):
                res = res * (a - b + i) // i
            return res

        length = k
        rank = n

        while True:
            cnt = comb(length - 1, k - 1)
            if rank <= cnt:
                break
            rank -= cnt
            length += 1

        result = 1 << (length - 1)
        remaining = k - 1

        for pos in range(length - 2, -1, -1):
            if remaining == 0:
                break
            count_zero = comb(pos, remaining)
            if rank > count_zero:
                rank -= count_zero
                result |= 1 << pos
                remaining -= 1

        return result

    def nthSmallestInteger(self, n: int, k: int) -> int:
        return self.nthSmallest(n, k)

    def kthSmallest(self, n: int, k: int) -> int:
        return self.nthSmallest(n, k)