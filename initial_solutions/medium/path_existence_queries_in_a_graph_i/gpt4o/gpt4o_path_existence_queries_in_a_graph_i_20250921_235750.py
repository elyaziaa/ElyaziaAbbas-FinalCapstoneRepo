class Solution:
    def pathExistenceQueries(self, n, nums, maxDiff, queries):
        parent = list(range(n))
        
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        
        def union(x, y):
            rootX = find(x)
            rootY = find(y)
            if rootX != rootY:
                parent[rootX] = rootY
        
        i = 0
        for j in range(n):
            while i < n and nums[j] - nums[i] > maxDiff:
                i += 1
            for k in range(i, j):
                union(k, j)
        
        answer = []
        for u, v in queries:
            answer.append(find(u) == find(v))
        
        return answer