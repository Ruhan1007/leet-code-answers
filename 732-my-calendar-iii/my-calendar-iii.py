class MyCalendarThree:
    def __init__(self):
        self.delta = {}  # time -> net change in overlap count

    def book(self, startTime: int, endTime: int) -> int:
        self.delta[startTime] = self.delta.get(startTime, 0) + 1
        self.delta[endTime] = self.delta.get(endTime, 0) - 1
        
        current = 0
        max_overlap = 0
        for t in sorted(self.delta):
            current += self.delta[t]
            max_overlap = max(max_overlap, current)
        return max_overlap