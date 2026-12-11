class Solution:

    def __init__(self, rects: List[List[int]]):
        self.rects = rects
        self.prefix = []
        total = 0

        for a, b, x, y in rects:
            total += (x - a + 1) * (y - b + 1)
            self.prefix.append(total)

        self.total = total

    def pick(self) -> List[int]:
        k = random.randint(1, self.total)
        i = bisect_left(self.prefix, k)

        a, b, x, y = self.rects[i]

        prev = self.prefix[i - 1] if i > 0 else 0
        k -= prev + 1

        width = x - a + 1

        return [a + k % width, b + k // width]
