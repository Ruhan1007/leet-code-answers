class MyCalendarTwo:
    def __init__(self):
        self.events = []          # List of all booked events
        self.double_booked = []   # List of double-booked intervals

    def book(self, startTime: int, endTime: int) -> bool:
        # Check if new event overlaps with any double-booked interval
        for s, e in self.double_booked:
            if startTime < e and s < endTime:
                return False  # Would cause triple booking
        
        # Find new double-booked intervals by checking overlap with existing events
        new_double = []
        for s, e in self.events:
            overlap_start = max(startTime, s)
            overlap_end = min(endTime, e)
            if overlap_start < overlap_end:
                new_double.append((overlap_start, overlap_end))
        
        # Add the new event and update double-booked intervals
        self.events.append((startTime, endTime))
        self.double_booked.extend(new_double)
        
        return True