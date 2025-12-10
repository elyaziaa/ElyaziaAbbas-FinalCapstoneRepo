class Solution:
    def numberOfAlternatingGroups(self, colors):
        count = 0
        for i in range(len(colors)):
            if colors[i] != colors[(i+1)%len(colors)] and colors[i] != colors[(i+2)%len(colors)]:
                count += 1
        return count