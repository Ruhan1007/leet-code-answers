
class Solution:
    def strangePrinter(self, s):
        from functools import lru_cache

        s=''.join(c for i,c in enumerate(s) if i==0 or c!=s[i-1])
        n=len(s)

        @lru_cache(None)
        def dp(l,r):
            if l>r:
                return 0

            res=1+dp(l+1,r)

            for i in range(l+1,r+1):
                if s[i]==s[l]:
                    res=min(res,dp(l+1,i-1)+dp(i,r))

            return res

        return dp(0,n-1)
