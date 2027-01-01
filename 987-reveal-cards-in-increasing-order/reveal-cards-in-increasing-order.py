class Solution:
    def deckRevealedIncreasing(self, deck: list[int]) -> list[int]:
        n = len(deck)
        deck.sort()
        q = list(range(n))
        head = 0
        ans = [0] * n

        for card in deck:
            idx = q[head]
            head += 1
            ans[idx] = card

            if head < len(q):
                q.append(q[head])
                head += 1

        return ans