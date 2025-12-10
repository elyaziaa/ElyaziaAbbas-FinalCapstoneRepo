class Solution:
    def processQueries(self, c, connections, queries):
        result = []
        grid = {i: i for i in range(1, c + 1)}
        
        def find(x):
            if grid[x] != x:
                grid[x] = find(grid[x])
            return grid[x]
        
        for query in queries:
            if query[0] == 1:
                x = query[1]
                if grid[x] == x:
                    result.append(x)
                else:
                    result.append(find(x))
            else:
                x = query[1]
                grid[x] = x
        
        return result