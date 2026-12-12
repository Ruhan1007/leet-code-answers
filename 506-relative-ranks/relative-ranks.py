class Solution:
    def findRelativeRanks(self, score):
        sorted_scores = sorted(score, reverse=True)
        ranks = {}

        medals = ["Gold Medal", "Silver Medal", "Bronze Medal"]

        for i, s in enumerate(sorted_scores):
            ranks[s] = medals[i] if i < 3 else str(i + 1)

        return [ranks[s] for s in score]