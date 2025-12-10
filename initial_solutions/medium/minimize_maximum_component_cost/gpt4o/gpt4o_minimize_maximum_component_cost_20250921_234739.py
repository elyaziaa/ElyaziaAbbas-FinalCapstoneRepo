class Solution:
    def minCost(self, n, edges, k):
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
        left, right = 0, len(edges) - 1
        result = 0

        while left <= right:
            mid = (left + right) // 2
            parent = list(range(n))
            rank = [0] * n
            components = n

            for i in range(mid + 1):
                u, v, w = edges[i]
                if find(u) != find(v):
                    union(u, v)
                    components -= 1

            if components <= k:
                result = edges[mid][2]
                right = mid - 1
            else:
                left = mid + 1

        return result