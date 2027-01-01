class Solution:
    def bagOfTokensScore(self, tokens: list[int], power: int) -> int:
        tokens.sort()
        i, j = 0, len(tokens) - 1
        score = 0
        ans = 0

        while i <= j:
            if power >= tokens[i]:
                power -= tokens[i]
                score += 1
                i += 1
                ans = max(ans, score)
            elif score > 0:
                power += tokens[j]
                score -= 1
                j -= 1
            else:
                break

        return ans