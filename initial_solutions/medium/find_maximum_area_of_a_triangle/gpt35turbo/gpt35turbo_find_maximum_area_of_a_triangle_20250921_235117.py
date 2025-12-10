class Solution:
    def maxArea(self, coords):
        max_area = -1
        for i in range(len(coords)):
            for j in range(i+1, len(coords)):
                for k in range(j+1, len(coords)):
                    x1, y1 = coords[i]
                    x2, y2 = coords[j]
                    x3, y3 = coords[k]
                    area = abs((x1*(y2-y3) + x2*(y3-y1) + x3*(y1-y2)) / 2)
                    if area > max_area:
                        max_area = area
        return 2 * max_area