class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq=sorted(Counter(s).values())
        return sum(freq[:-k]) if len(freq)>k else 0