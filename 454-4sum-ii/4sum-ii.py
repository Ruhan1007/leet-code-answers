class Solution:
    def fourSumCount(self, nums1: List[int], nums2: List[int], nums3: List[int], nums4: List[int]) -> int:
        from collections import Counter

        sums = Counter(a + b for a in nums1 for b in nums2)

        count = 0
        for c in nums3:
            for d in nums4:
                count += sums[-(c + d)]

        return count