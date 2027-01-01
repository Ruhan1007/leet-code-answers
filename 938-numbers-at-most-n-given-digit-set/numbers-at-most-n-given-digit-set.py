class Solution:
    def atMostNGivenDigitSet(self, digits: list[str], n: int) -> int:
        s = str(n)
        L = len(s)
        m = len(digits)
        allowed = set(digits)
        total = 0

        for length in range(1, L):
            total += m ** length

        for i, ch in enumerate(s):
            for d in digits:
                if d < ch:
                    total += m ** (L - i - 1)
                else:
                    break

            if ch not in allowed:
                return total

        return total + 1