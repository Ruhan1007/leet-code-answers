
class Solution:
    def minStickers(self, stickers: List[str], target: str) -> int:
        from collections import Counter
        stickers = [Counter(s) for s in stickers]
        memo = {"": 0}
        def dfs(rem):
            if rem in memo:
                return memo[rem]
            cnt = Counter(rem)
            ans = float('inf')
            for sticker in stickers:
                if sticker[rem[0]] == 0:
                    continue
                nxt = ''.join(c * max(0, cnt[c] - sticker[c]) for c in sorted(cnt))
                res = dfs(nxt)
                if res != -1:
                    ans = min(ans, res + 1)
            memo[rem] = -1 if ans == float('inf') else ans
            return memo[rem]
        return dfs(target)
