class Solution:
    def distanceSum(self, m, n, k):
        MOD = 10**9 + 7
        
        def manhattan_distance(x1, y1, x2, y2):
            return abs(x1 - x2) + abs(y1 - y2)
        
        def calculate_arrangement(x, y, remaining):
            if remaining == 0:
                return 0
            
            total_distance = 0
            for i in range(x, m):
                for j in range(y, n):
                    total_distance += calculate_arrangement(i, j, remaining - 1)
            
            return total_distance
        
        total_distance = 0
        for i in range(m):
            for j in range(n):
                total_distance += calculate_arrangement(i, j, k - 1)
        
        return total_distance % MOD