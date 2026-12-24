class Solution:
    def minSwapsCouples(self, row: List[int]) -> int:

        n = len(row)
        pos = {}

        # Store each person's current position
        for i in range(n):
            pos[row[i]] = i

        swaps = 0

        for i in range(0, n, 2):

            first = row[i]

            # Find the partner
            partner = first ^ 1

            # Check if they are already together
            if row[i + 1] != partner:

                # Find partner's current position
                j = pos[partner]

                # Swap the people
                other = row[i + 1]

                row[i + 1], row[j] = row[j], row[i + 1]

                # Update positions
                pos[partner] = i + 1
                pos[other] = j

                swaps += 1

        return swaps
