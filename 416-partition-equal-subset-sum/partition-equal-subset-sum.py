class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)

        if total % 2 != 0:
            return False

        target = total // 2
        dp = {0}

        for num in nums:
            dp |= {x + num for x in dp}

            if target in dp:
                return True

        return False