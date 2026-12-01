class Solution:
    def toHex(self, num: int) -> str:
        if num == 0:
            return "0"

        digits = "0123456789abcdef"
        num &= 0xFFFFFFFF
        result = ""

        while num:
            result = digits[num & 15] + result
            num >>= 4

        return result