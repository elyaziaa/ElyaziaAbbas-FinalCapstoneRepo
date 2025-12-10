class Solution:
    def solve(self, coords):
        from collections import defaultdict
        
        x_map = defaultdict(list)
        y_map = defaultdict(list)
        
        for x, y in coords:
            x_map[x].append(y)
            y_map[y].append(x)
        
        max_area = 0
        
        for x, y_list in x_map.items():
            if len(y_list) < 2:
                continue
            y_list.sort()
            max_height = y_list[-1] - y_list[0]
            for i in range(len(y_list) - 1):
                for j in range(i + 1, len(y_list)):
                    height = y_list[j] - y_list[i]
                    if height == 0:
                        continue
                    for y in [y_list[i], y_list[j]]:
                        if len(y_map[y]) < 2:
                            continue
                        x_list = y_map[y]
                        x_list.sort()
                        max_base = x_list[-1] - x_list[0]
                        for k in range(len(x_list) - 1):
                            for l in range(k + 1, len(x_list)):
                                base = x_list[l] - x_list[k]
                                if base == 0:
                                    continue
                                area = base * height
                                if area > max_area:
                                    max_area = area
        
        return max_area if max_area > 0 else -1
