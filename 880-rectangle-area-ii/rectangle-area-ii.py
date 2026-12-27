class Solution:
    def rectangleArea(self, rectangles: list[list[int]]) -> int:
        MOD = 10**9 + 7
        events = []
        for x1, y1, x2, y2 in rectangles:
            events.append((x1, 1, y1, y2))
            events.append((x2, -1, y1, y2))
        events.sort()
        
        def get_height(active):
            if not active:
                return 0
            intervals = sorted(active)
            total = 0
            cur_start, cur_end = intervals[0]
            for s, e in intervals[1:]:
                if s > cur_end:
                    total += cur_end - cur_start
                    cur_start, cur_end = s, e
                else:
                    cur_end = max(cur_end, e)
            total += cur_end - cur_start
            return total
        
        area = 0
        active = []
        prev_x = events[0][0]
        
        i = 0
        while i < len(events):
            x = events[i][0]
            height = get_height(active)
            area = (area + (x - prev_x) * height) % MOD
            while i < len(events) and events[i][0] == x:
                _, typ, y1, y2 = events[i]
                if typ == 1:
                    active.append((y1, y2))
                else:
                    active.remove((y1, y2))
                i += 1
            prev_x = x
        
        return area