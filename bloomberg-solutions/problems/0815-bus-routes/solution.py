from collections import defaultdict, deque

class Solution:
    def numBusesToDestination(self, routes, source: int, target: int) -> int:
        if source == target:
            return 0
        serving = defaultdict(list)
        for bus, stops in enumerate(routes):
            for stop in stops:
                serving[stop].append(bus)
        queue = deque([(source, 0)])
        seen_stops, seen_buses = {source}, set()
        while queue:
            stop, buses = queue.popleft()
            for bus in serving[stop]:
                if bus in seen_buses:
                    continue
                seen_buses.add(bus)
                for next_stop in routes[bus]:
                    if next_stop == target:
                        return buses + 1
                    if next_stop not in seen_stops:
                        seen_stops.add(next_stop)
                        queue.append((next_stop, buses + 1))
        return -1
