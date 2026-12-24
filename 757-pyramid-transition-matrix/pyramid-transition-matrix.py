class Solution:
    def pyramidTransition(self, bottom: str, allowed: List[str]) -> bool:
        mp = {}
        for pattern in allowed:
            pair = pattern[:2]
            top = pattern[2]

            if pair not in mp:
                mp[pair] = []

            mp[pair].append(top)
        memo = {}
        def dfs(row):
            if len(row) == 1:
                return True

            if row in memo:
                return memo[row]

            def build(next_row, i):

                if i == len(row) - 1:
                    return dfs(next_row)

                pair = row[i:i+2]

                if pair not in mp:
                    return False

                for ch in mp[pair]:
                    if build(next_row + ch, i + 1):
                        return True

                return False

            memo[row] = build("", 0)

            return memo[row]

        return dfs(bottom)
