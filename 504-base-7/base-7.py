class Solution:
    def convertToBase7(self, num):
        return ("-" if num < 0 else "") + (self.convertToBase7(-num) if num < 0 else self.convert(num))

    def convert(self, num):
        if num < 7:
            return str(num)
        return self.convert(num // 7) + str(num % 7)