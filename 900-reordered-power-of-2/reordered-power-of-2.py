class Solution:
    def reorderedPowerOf2(self, n: int) -> bool:
        target = sorted(str(n))
        p = 1
        while p <= 10**10:
            if sorted(str(p)) == target:
                return True
            p *= 2
        return False