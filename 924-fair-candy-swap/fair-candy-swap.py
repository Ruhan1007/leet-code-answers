class Solution:
    def fairCandySwap(self, aliceSizes: list[int], bobSizes: list[int]) -> list[int]:
        sum_a = sum(aliceSizes)
        sum_b = sum(bobSizes)
        diff = (sum_a - sum_b) // 2
        bob_set = set(bobSizes)

        for a in aliceSizes:
            b = a - diff
            if b in bob_set:
                return [a, b]

        return []