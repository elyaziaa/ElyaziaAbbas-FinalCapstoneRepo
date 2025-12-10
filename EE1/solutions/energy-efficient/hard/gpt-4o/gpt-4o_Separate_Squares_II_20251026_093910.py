class Solution:
    def solve(self, squares):
        events = []
        for x, y, l in squares:
            events.append((y, x, x + l, 1))
            events.append((y + l, x, x + l, -1))
        
        events.sort()
        
        def calculate_area(y_limit):
            active_intervals = []
            last_y = 0
            total_area = 0
            for y, x1, x2, typ in events:
                if y >= y_limit:
                    break
                if active_intervals:
                    active_intervals.sort()
                    current_x = active_intervals[0][0]
                    for start, end in active_intervals:
                        if start > current_x:
                            total_area += (y - last_y) * (current_x - active_intervals[0][0])
                            active_intervals[0] = (current_x, end)
                        current_x = max(current_x, end)
                    total_area += (y - last_y) * (current_x - active_intervals[0][0])
                if typ == 1:
                    active_intervals.append((x1, x2))
                else:
                    active_intervals.remove((x1, x2))
                last_y = y
            return total_area
        
        total_area = calculate_area(float('inf'))
        low, high = 0, max(y + l for _, y, l in squares)
        
        while high - low > 1e-5:
            mid = (low + high) / 2
            if calculate_area(mid) * 2 >= total_area:
                high = mid
            else:
                low = mid
        
        return low
