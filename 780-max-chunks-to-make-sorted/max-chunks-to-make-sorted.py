class Solution:
    def maxChunksToSorted(self, arr: List[int]) -> int:
        chunks = 0
        max_seen = 0

        for i, num in enumerate(arr):
            max_seen = max(max_seen, num)

            # A chunk can end when max_seen equals the current index
            if max_seen == i:
                chunks += 1

        return chunks
