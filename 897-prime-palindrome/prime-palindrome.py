class Solution:
    def primePalindrome(self, n: int) -> int:
        def is_prime(x):
            if x < 2:
                return False
            if x % 2 == 0:
                return x == 2
            for i in range(3, int(x**0.5) + 1, 2):
                if x % i == 0:
                    return False
            return True
        
        def is_palindrome(x):
            s = str(x)
            return s == s[::-1]
        
        if n <= 2:
            return 2
        
        while True:
            if is_palindrome(n) and is_prime(n):
                return n
            
            n += 1
            
            if 10**7 < n < 10**8:
                n = 10**8