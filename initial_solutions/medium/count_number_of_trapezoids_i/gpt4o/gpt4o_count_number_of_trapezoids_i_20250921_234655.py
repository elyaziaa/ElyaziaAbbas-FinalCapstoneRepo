class Solution:
    def countTrapezoids(self, points):
        from collections import defaultdict
        MOD = 10**9 + 7
        
        y_map = defaultdict(list)
        for x, y in points:
            y_map[y].append(x)
        
        total_trapezoids = 0
        
        for y1 in y_map:
            for y2 in y_map:
                if y1 >= y2:
                    continue
                
                x1_list = y_map[y1]
                x2_list = y_map[y2]
                
                x1_list.sort()
                x2_list.sort()
                
                i, j = 0, 0
                count_x1 = len(x1_list)
                count_x2 = len(x2_list)
                
                while i < count_x1 and j < count_x2:
                    if x1_list[i] < x2_list[j]:
                        i += 1
                    elif x1_list[i] > x2_list[j]:
                        j += 1
                    else:
                        i += 1
                        j += 1
                
                total_trapezoids += (count_x1 * count_x2 - i * j)
                total_trapezoids %= MOD
        
        return total_trapezoids