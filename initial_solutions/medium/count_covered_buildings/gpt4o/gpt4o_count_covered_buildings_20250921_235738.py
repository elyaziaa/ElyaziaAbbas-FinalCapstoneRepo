class Solution:
    def countCoveredBuildings(self, n, buildings):
        building_set = set((x, y) for x, y in buildings)
        covered_count = 0
        
        for x, y in buildings:
            if ((x - 1, y) in building_set and
                (x + 1, y) in building_set and
                (x, y - 1) in building_set and
                (x, y + 1) in building_set):
                covered_count += 1
        
        return covered_count