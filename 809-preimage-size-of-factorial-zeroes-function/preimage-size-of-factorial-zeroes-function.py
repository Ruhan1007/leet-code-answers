class Solution:
    def preimageSizeFZF(self, k: int) -> int:
        def trailingZeroes(n: int) -> int:
            count = 0
            while n > 0:
                n //= 5
                count += n
            return count

        def lower_bound(target: int) -> int:
            lo, hi = 0, 5 * (target + 1)
            while lo < hi:
                mid = (lo + hi) // 2
                if trailingZeroes(mid) < target:
                    lo = mid + 1
                else:
                    hi = mid
            return lo

        left = lower_bound(k)
        right = lower_bound(k + 1)
        return right - left