class Solution:
    def solve(self, coords):
        max_area = -1
        n = len(coords)
        
        for i in range(n):
            for j in range(i+1, n):
                for k in range(j+1, n):
                    x1, y1 = coords[i]
                    x2, y2 = coords[j]
                    x3, y3 = coords[k]
                    
                    area = abs((x1*(y2-y3) + x2*(y3-y1) + x3*(y1-y2)) / 2)
                    
                    if area > max_area and (x1 == x2 or x2 == x3 or x1 == x3 or y1 == y2 or y2 == y3 or y1 == y3):
                        max_area = area
        
        return int(2 * max_area) if max_area != -1 else -1