from fractions import Fraction

class Solution:
    def fractionAddition(self, expression: str) -> str:
        result = Fraction(0, 1)
        for part in expression.replace('-', '+-').split('+'):
            if part:
                a, b = map(int, part.split('/'))
                result += Fraction(a, b)
        return f"{result.numerator}/{result.denominator}"
