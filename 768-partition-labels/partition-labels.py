class Solution:
    def partitionLabels(self, s: str) -> List[int]:

        # Store the last occurrence of each character
        last = {}

        for i, ch in enumerate(s):
            last[ch] = i

        result = []
        start = 0
        end = 0

        for i, ch in enumerate(s):

            # Extend partition to the last occurrence
            end = max(end, last[ch])

            # Current partition is complete
            if i == end:
                result.append(end - start + 1)
                start = i + 1

        return result
