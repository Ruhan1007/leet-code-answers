class Solution:
    def judgePoint24(self, cards: List[int]) -> bool:
        def solve(nums):
            if len(nums) == 1:
                return abs(nums[0] - 24) < 1e-6
            for i in range(len(nums)):
                for j in range(i + 1, len(nums)):
                    a, b = nums[i], nums[j]
                    rest = [nums[k] for k in range(len(nums)) if k != i and k != j]
                    vals = [a + b, a - b, b - a, a * b]
                    if abs(b) > 1e-6:
                        vals.append(a / b)
                    if abs(a) > 1e-6:
                        vals.append(b / a)
                    for v in vals:
                        if solve(rest + [v]):
                            return True
            return False
        return solve([float(x) for x in cards])
