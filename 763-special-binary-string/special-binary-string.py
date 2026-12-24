class Solution:
    def makeLargestSpecial(self, s: str) -> str:

        count = 0
        start = 0
        parts = []

        for i, ch in enumerate(s):

            if ch == '1':
                count += 1
            else:
                count -= 1

            # Found a special substring
            if count == 0:

                # Recursively process the inside
                inner = self.makeLargestSpecial(s[start + 1:i])

                parts.append('1' + inner + '0')

                start = i + 1

        # Sort in descending lexicographical order
        parts.sort(reverse=True)

        return ''.join(parts)
