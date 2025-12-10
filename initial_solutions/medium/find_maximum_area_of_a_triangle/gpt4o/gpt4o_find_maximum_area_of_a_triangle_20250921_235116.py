class Solution:
    def maxArea(self, coords):
        from collections import defaultdict
        
        x_map = defaultdict(list)
        y_map = defaultdict(list)
        
        for x, y in coords:
            x_map[x].append(y)
            y_map[y].append(x)
        
        max_area = 0
        
        for x in x_map:
            y_list = sorted(x_map[x])
            if len(y_list) > 1:
                max_area = max(max_area, y_list[-1] - y_list[0])
        
        for y in y_map:
            x_list = sorted(y_map[y])
            if len(x_list) > 1:
                max_area = max(max_area, x_list[-1] - x_list[0])
        
        return max_area if max_area > 0 else -1