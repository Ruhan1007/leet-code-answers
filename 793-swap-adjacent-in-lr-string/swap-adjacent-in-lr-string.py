class Solution:
    def canTransform(self, start: str, result: str) -> bool:
        if start.replace('X', '') != result.replace('X', ''):
            return False

        i = j = 0
        n = len(start)

        while i < n and j < n:

            # Skip empty spaces
            while i < n and start[i] == 'X':
                i += 1

            while j < n and result[j] == 'X':
                j += 1

            # Both strings should finish together
            if i == n or j == n:
                return i == n and j == n

            # Characters must match
            if start[i] != result[j]:
                return False

            # L cannot move to the right
            if start[i] == 'L' and i < j:
                return False

            # R cannot move to the left
            if start[i] == 'R' and i > j:
                return False

            i += 1
            j += 1

        return True
