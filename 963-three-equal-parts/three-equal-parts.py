class Solution:
    def threeEqualParts(self, arr: list[int]) -> list[int]:
        n = len(arr)
        ones = [i for i, x in enumerate(arr) if x == 1]

        if len(ones) % 3 != 0:
            return [-1, -1]

        if len(ones) == 0:
            return [0, n - 1]

        k = len(ones) // 3
        p0 = ones[0]
        p1 = ones[k]
        p2 = ones[2 * k]
        length = n - p2

        third = arr[p2:n]
        if arr[p0:p0 + length] != third or arr[p1:p1 + length] != third:
            return [-1, -1]

        return [p0 + length - 1, p1 + length]