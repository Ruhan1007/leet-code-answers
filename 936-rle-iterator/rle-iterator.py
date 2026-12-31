class RLEIterator:
    def __init__(self, encoding: list[int]):
        self.encoding = encoding
        self.i = 0

    def next(self, n: int) -> int:
        while self.i < len(self.encoding):
            count = self.encoding[self.i]
            value = self.encoding[self.i + 1]

            if count >= n:
                self.encoding[self.i] -= n
                return value

            n -= count
            self.i += 2

        return -1