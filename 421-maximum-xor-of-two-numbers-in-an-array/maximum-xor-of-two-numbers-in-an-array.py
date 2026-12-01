class Solution:
    def findMaximumXOR(self, nums: List[int]) -> int:
        result = 0
        mask = 0

        for i in range(30, -1, -1):
            mask |= 1 << i
            prefixes = {num & mask for num in nums}
            candidate = result | (1 << i)

            for prefix in prefixes:
                if (candidate ^ prefix) in prefixes:
                    result = candidate
                    break

        return result