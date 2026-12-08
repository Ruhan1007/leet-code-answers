class Solution:
    def medianSlidingWindow(self, nums: List[int], k: int) -> List[float]:
        window = SortedList(nums[:k])
        result = []

        for i in range(k, len(nums) + 1):
            if k % 2:
                result.append(float(window[k // 2]))
            else:
                result.append((window[k // 2 - 1] + window[k // 2]) / 2)

            if i < len(nums):
                window.remove(nums[i - k])
                window.add(nums[i])

        return result

