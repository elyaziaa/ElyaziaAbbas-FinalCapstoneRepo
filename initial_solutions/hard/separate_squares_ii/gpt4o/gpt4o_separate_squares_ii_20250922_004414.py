class Solution:
    def separateSquares(self, squares):
        def calculate_area(y_line):
            events = []
            for x, y, l in squares:
                if y + l > y_line:
                    events.append((x, max(y, y_line), min(y + l, y_line)))
            events.sort()
            
            total_area = 0
            active_intervals = []
            last_x = None
            
            for x, y_start, y_end in events:
                if last_x is not None and active_intervals:
                    total_area += (x - last_x) * (active_intervals[-1][1] - active_intervals[0][0])
                
                last_x = x
                active_intervals.append((y_start, y_end))
                active_intervals.sort()
                
                merged_intervals = []
                current_start, current_end = active_intervals[0]
                
                for start, end in active_intervals:
                    if start > current_end:
                        merged_intervals.append((current_start, current_end))
                        current_start, current_end = start, end
                    else:
                        current_end = max(current_end, end)
                
                merged_intervals.append((current_start, current_end))
                active_intervals = merged_intervals
            
            return total_area
        
        total_area = calculate_area(float('-inf'))
        low, high = 0, 10**9
        
        while high - low > 1e-5:
            mid = (low + high) / 2
            area_below = calculate_area(mid)
            if area_below * 2 < total_area:
                low = mid
            else:
                high = mid
        
        return low