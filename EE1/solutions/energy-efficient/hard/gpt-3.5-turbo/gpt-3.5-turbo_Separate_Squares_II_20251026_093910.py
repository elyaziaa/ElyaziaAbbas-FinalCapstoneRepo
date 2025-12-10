class Solution:
    def solve(self, squares):
        events = []
        for x, y, l in squares:
            events.append((y, l))
            events.append((y + l, -l))
        
        events.sort()
        
        total_area = 0
        for i in range(len(events) - 1):
            total_area += events[i][1]
            if total_area == 0:
                return events[i][0]
        
        return -1.0 # If no solution is found, return -1.0.