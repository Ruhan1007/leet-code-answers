class Solution:
    def minSwap(self, nums1: list[int], nums2: list[int]) -> int:
        n = len(nums1)
        keep = [float('inf')] * n
        swap = [float('inf')] * n
        keep[0] = 0
        swap[0] = 1
        
        for i in range(1, n):
            if nums1[i - 1] < nums1[i] and nums2[i - 1] < nums2[i]:
                keep[i] = min(keep[i], keep[i - 1])
                swap[i] = min(swap[i], swap[i - 1] + 1)
            if nums2[i - 1] < nums1[i] and nums1[i - 1] < nums2[i]:
                keep[i] = min(keep[i], swap[i - 1])
                swap[i] = min(swap[i], keep[i - 1] + 1)
        
        return min(keep[n - 1], swap[n - 1])