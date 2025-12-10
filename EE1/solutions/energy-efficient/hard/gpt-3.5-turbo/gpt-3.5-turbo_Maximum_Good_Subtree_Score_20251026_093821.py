class Solution:
    def solve(self, vals, par):
        MOD = 10**9 + 7
        
        def dfs(node):
            count = [0] * 10
            count[vals[node]] = 1
            total = vals[node]
            for child in graph[node]:
                child_count, child_total = dfs(child)
                for i in range(10):
                    count[i] += child_count[i]
                total += child_total
            
            max_score = 0
            for i in range(10):
                if count[i] > 1:
                    count[i] -= 1
                    total -= i
            max_score = total
            
            return count, max_score
        
        n = len(vals)
        graph = [[] for _ in range(n)]
        for i in range(1, n):
            graph[par[i]].append(i)
        
        _, result = dfs(0)
        
        return result % MOD