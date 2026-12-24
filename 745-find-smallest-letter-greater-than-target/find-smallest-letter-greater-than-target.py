class Solution:
    def nextGreatestLetter(self, letters, target):
        lo, hi = 0, len(letters)
        
        while lo < hi:
            mid = (lo + hi) // 2
            if letters[mid] <= target:
                lo = mid + 1
            else:
                hi = mid
        
        # If lo == len(letters), no character is greater → wrap around
        return letters[lo] if lo < len(letters) else letters[0]