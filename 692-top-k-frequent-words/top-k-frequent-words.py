
class Solution:
    def topKFrequent(self, words: List[str], k: int) -> List[str]:
        from collections import Counter
        freq = Counter(words)
        return sorted(freq, key=lambda x: (-freq[x], x))[:k]
