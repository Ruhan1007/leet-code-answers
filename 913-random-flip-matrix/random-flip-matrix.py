class Solution:

    def __init__(self, m: int, n: int):
        self.m = m
        self.n = n
        self.total = m * n
        self.used = {}

    def flip(self):
        r = random.randrange(self.total)
        self.total -= 1

        x = self.used.get(r, r)
        self.used[r] = self.used.get(self.total, self.total)

        return [x // self.n, x % self.n]

    def reset(self):
        self.total = self.m * self.n
        self.used = {}