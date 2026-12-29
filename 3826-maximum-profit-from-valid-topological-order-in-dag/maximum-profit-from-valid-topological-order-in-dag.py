class Solution:
    def maxProfit(self, n: int, edges: list[list[int]], score: list[int]) -> int:
        if not edges:
            return sum(s * (i + 1) for i, s in enumerate(sorted(score)))
        
        pre = [0] * n
        for u, v in edges:
            pre[v] |= 1 << u
        
        full = (1 << n) - 1
        dp = [-1] * (1 << n)
        dp[0] = 0
        
        for mask in range(1 << n):
            cur = dp[mask]
            if cur < 0:
                continue
            
            pos = mask.bit_count() + 1
            rem = full ^ mask
            
            while rem:
                b = rem & -rem
                v = b.bit_length() - 1
                
                if (mask & pre[v]) == pre[v]:
                    nm = mask | b
                    val = cur + score[v] * pos
                    if val > dp[nm]:
                        dp[nm] = val
                
                rem ^= b
        
        return dp[full]