from collections import deque

class Solution:
    def advantageCount(self, nums1: list[int], nums2: list[int]) -> list[int]:
        n = len(nums1)
        a = deque(sorted(nums1))
        order = sorted(range(n), key=lambda i: nums2[i], reverse=True)
        result = [0] * n

        for i in order:
            if a[-1] > nums2[i]:
                result[i] = a.pop()
            else:
                result[i] = a.popleft()

        return result