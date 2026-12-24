class Solution:
    def monotoneIncreasingDigits(self, n: int) -> int:
        digits = list(str(n))
        length = len(digits)
        
        # Find the first index i where digits[i] > digits[i+1]
        i = 1
        while i < length and digits[i-1] <= digits[i]:
            i += 1
        
        if i < length:
            # Backtrack: fix the violation by decrementing and propagating left
            while i > 0 and digits[i-1] > digits[i]:
                digits[i-1] = str(int(digits[i-1]) - 1)
                i -= 1
            # Set all digits after the modified position to '9'
            for j in range(i + 1, length):
                digits[j] = '9'
        
        return int(''.join(digits))