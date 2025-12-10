class Solution:
    def goodSubtreeSum(self, vals, par):
        MOD = 10**9 + 7
        
        def dfs(node):
            count = [0] * 10
            total = vals[node]
            for child in graph[node]:
                child_count, child_total = dfs(child)
                for i in range(10):
                    count[i] += child_count[i]
                total += child_total
            
            count[int(str(vals[node])[0])] += 1
            return count, total
        
        graph = {i: [] for i in range(len(vals))}
        for i, p in enumerate(par):
            graph[p].append(i)
        
        maxScore = [0] * len(vals)
        count, total = dfs(0)
        
        for i in range(len(vals)):
            maxScore[i] = total - sum(int(str(vals[i])[j]) * count[j] for j in range(10)) + vals[i]
        
        return sum(maxScore) % MOD