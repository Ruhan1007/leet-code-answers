class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        M = 100000
        
        # Case 1: Replace one element with 100000
        # Keep the two largest numbers
        opt1 = nums[-1] * nums[-2] * M
        # Keep the two smallest (most negative) numbers
        opt2 = nums[0] * nums[1] * M
        
        # Case 2: Replace one element with -100000
        # Keep the largest positive and the most negative
        opt3 = nums[-1] * nums[0] * -M
        # Keep the second largest and second smallest
        opt4 = nums[-2] * nums[1] * -M
        
        return max(opt1, opt2, opt3, opt4)