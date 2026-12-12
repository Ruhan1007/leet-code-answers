class Solution:
    def findPairs(self, nums: List[int], k: int) -> int:
        count = Counter(nums)

        if k == 0:
            return sum(1 for num in count if count[num] > 1)

        seen = set(nums)
        return sum(1 for num in seen if num + k in seen)