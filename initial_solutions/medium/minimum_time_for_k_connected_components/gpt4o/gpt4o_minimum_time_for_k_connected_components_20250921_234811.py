class Solution:
    def minTime(self, n, edges, k):
        if k > n:
            return -1
        
        edges.sort(key=lambda x: x[2])
        
        parent = list(range(n))
        rank = [1] * n
        
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        
        def union(x, y):
            rootX = find(x)
            rootY = find(y)
            if rootX != rootY:
                if rank[rootX] > rank[rootY]:
                    parent[rootY] = rootX
                elif rank[rootX] < rank[rootY]:
                    parent[rootX] = rootY
                else:
                    parent[rootY] = rootX
                    rank[rootX] += 1
                return True
            return False
        
        components = n
        for u, v, time in edges:
            if components <= k:
                break
            if union(u, v):
                components -= 1
        
        if components <= k:
            return 0
        
        for u, v, time in edges:
            if union(u, v):
                components -= 1
            if components == k:
                return time
        
        return -1