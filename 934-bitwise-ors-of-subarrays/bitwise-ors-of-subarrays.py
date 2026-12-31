class Solution:
    def subarrayBitwiseORs(self, arr: list[int]) -> int:
        result = set()
        current = set()

        for num in arr:
            current = {num} | {x | num for x in current}
            result |= current

        return len(result)