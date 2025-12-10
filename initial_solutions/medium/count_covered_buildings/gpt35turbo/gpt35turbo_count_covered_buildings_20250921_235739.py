class Solution:
    def countCoveredBuildings(self, n, buildings):
        covered = 0
        for x, y in buildings:
            if any((x-1, y) in buildings, (x+1, y) in buildings, (x, y-1) in buildings, (x, y+1) in buildings):
                covered += 1
        return covered