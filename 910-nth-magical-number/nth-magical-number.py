class Solution:
    def nthMagicalNumber(self, n: int, a: int, b: int) -> int:
        MOD = 10**9 + 7
        
        def gcd(x, y):
            while y:
                x, y = y, x % y
            return x
        
        lcm = a // gcd(a, b) * b
        lo, hi = 1, min(a, b) * n
        
        while lo < hi:
            mid = (lo + hi) // 2
            count = mid // a + mid // b - mid // lcm
            if count >= n:
                hi = mid
            else:
                lo = mid + 1
        
        return lo % MOD