class Solution:
    def numBusesToDestination(self, routes: list[list[int]], source: int, target: int) -> int:
        if source == target:
            return 0
        
        stop_to_buses = {}
        for i, route in enumerate(routes):
            for stop in route:
                if stop not in stop_to_buses:
                    stop_to_buses[stop] = []
                stop_to_buses[stop].append(i)
        
        if source not in stop_to_buses or target not in stop_to_buses:
            return -1
        
        visited_buses = set()
        visited_stops = {source}
        queue = [source]
        buses_taken = 0
        
        while queue:
            buses_taken += 1
            next_queue = []
            for stop in queue:
                for bus in stop_to_buses.get(stop, []):
                    if bus in visited_buses:
                        continue
                    visited_buses.add(bus)
                    for next_stop in routes[bus]:
                        if next_stop == target:
                            return buses_taken
                        if next_stop not in visited_stops:
                            visited_stops.add(next_stop)
                            next_queue.append(next_stop)
            queue = next_queue
        
        return -1