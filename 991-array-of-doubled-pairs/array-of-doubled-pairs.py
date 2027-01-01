from collections import Counter

class Solution:
    def canReorderDoubled(self, arr: list[int]) -> bool:
        count = Counter(arr)

        if count[0] % 2 != 0:
            return False
        count[0] = 0

        for x in sorted(count, key=abs):
            if count[x] == 0:
                continue
            y = 2 * x
            if count[y] < count[x]:
                return False
            count[y] -= count[x]
            count[x] = 0

        return True