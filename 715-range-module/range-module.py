class RangeModule:

    def __init__(self):
        self.ranges = []

    def addRange(self, left: int, right: int) -> None:
        merged = []
        for l, r in self.ranges:
            if r < left:
                merged.append((l, r))
            elif right < l:
                merged.append((left, right))
                left, right = l, r
            else:
                left = min(left, l)
                right = max(right, r)
        merged.append((left, right))
        self.ranges = merged

    def queryRange(self, left: int, right: int) -> bool:
        for l, r in self.ranges:
            if l <= left and right <= r:
                return True
            if l > left:
                return False
        return False

    def removeRange(self, left: int, right: int) -> None:
        updated = []
        for l, r in self.ranges:
            if r <= left or l >= right:
                updated.append((l, r))
            else:
                if l < left:
                    updated.append((l, left))
                if r > right:
                    updated.append((right, r))
        self.ranges = updated
