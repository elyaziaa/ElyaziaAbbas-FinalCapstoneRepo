class Solution:
    def solve(self, grid, pattern):
        m, n = len(grid), len(grid[0])
        p_len = len(pattern)
        
        def find_horizontal_matches():
            horizontal_matches = set()
            for i in range(m):
                row = ''.join(grid[i])
                for start in range(n):
                    if row[start:] + row[:start] == pattern:
                        for k in range(p_len):
                            horizontal_matches.add((i, (start + k) % n))
            return horizontal_matches
        
        def find_vertical_matches():
            vertical_matches = set()
            for j in range(n):
                col = ''.join(grid[i][j] for i in range(m))
                for start in range(m):
                    if col[start:] + col[:start] == pattern:
                        for k in range(p_len):
                            vertical_matches.add(((start + k) % m, j))
            return vertical_matches
        
        horizontal_matches = find_horizontal_matches()
        vertical_matches = find_vertical_matches()
        
        return len(horizontal_matches & vertical_matches)
