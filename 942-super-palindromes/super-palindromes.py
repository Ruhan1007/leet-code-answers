class Solution:
    def superpalindromesInRange(self, left: str, right: str) -> int:
        L = int(left)
        R = int(right)

        def is_palindrome(x: int) -> bool:
            s = str(x)
            return s == s[::-1]

        count = 0
        for i in range(1, 100000):
            s = str(i)

            odd = int(s + s[:-1][::-1])
            if L <= odd * odd <= R and is_palindrome(odd * odd):
                count += 1

            even = int(s + s[::-1])
            if L <= even * even <= R and is_palindrome(even * even):
                count += 1

        return count