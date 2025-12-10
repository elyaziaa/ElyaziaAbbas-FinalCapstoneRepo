class Solution:
    def solve(self, n, edges, k):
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

        edges.sort(key=lambda x: x[2])
        parent = list(range(n))
        rank = [0] * n
        components = n

        max_cost = 0
        for u, v, w in edges:
            if find(u) != find(v):
                union(u, v)
                components -= 1
                max_cost = max(max_cost, w)
                if components == k:
                    break

        return max_cost
