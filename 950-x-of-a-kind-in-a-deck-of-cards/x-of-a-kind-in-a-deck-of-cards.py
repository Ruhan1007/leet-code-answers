class Solution:
    def hasGroupsSizeX(self, deck: list[int]) -> bool:
        count = {}
        for x in deck:
            count[x] = count.get(x, 0) + 1

        def gcd(a, b):
            while b:
                a, b = b, a % b
            return a

        g = 0
        for freq in count.values():
            g = gcd(g, freq)

        return g > 1