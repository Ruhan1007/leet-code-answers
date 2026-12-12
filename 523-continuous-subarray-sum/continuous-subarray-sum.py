class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        remainder = 0
        seen = {0: -1}

        for i, num in enumerate(nums):
            remainder = (remainder + num) % k

            if remainder in seen:
                if i - seen[remainder] >= 2:
                    return True
            else:
                seen[remainder] = i

        return False