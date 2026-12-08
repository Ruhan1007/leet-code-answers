class Solution:
    def largestPalindrome(self, n: int) -> int:
        if n == 1:
            return 9

        upper = 10 ** n - 1
        lower = 10 ** (n - 1)

        for i in range(upper, lower - 1, -1):
            s = str(i)
            palindrome = int(s + s[::-1])

            x = upper
            while x * x >= palindrome:
                if palindrome % x == 0:
                    return palindrome % 1337
                x -= 1

        return 0
