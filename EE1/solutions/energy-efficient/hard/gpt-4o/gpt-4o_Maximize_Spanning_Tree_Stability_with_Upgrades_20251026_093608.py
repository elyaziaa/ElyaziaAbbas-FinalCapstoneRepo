
class Solution:
    def solve(self, n, edges, k):
        parent = list(range(n))
        rank = [0] * n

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

        must_edges = []
        optional_edges = []

        for u, v, s, must in edges:
            if must == 1:
                must_edges.append((s, u, v))
            else:
                optional_edges.append((s, u, v))

        must_edges.sort()
        optional_edges.sort()

        mst_strength = float('inf')
        mst_edges = 0

        for s, u, v in must_edges:
            if union(u, v):
                mst_strength = min(mst_strength, s)
                mst_edges += 1

        if mst_edges > n - 1:
            return -1

        optional_edges.sort(key=lambda x: x[0], reverse=True)
        upgraded_edges = []

        for s, u, v in optional_edges:
            if mst_edges == n - 1:
                break
            if union(u, v):
                mst_strength = min(mst_strength, s)
                mst_edges += 1
                upgraded_edges.append((s * 2, u, v))

        if mst_edges < n - 1:
            return -1

        upgraded_edges.sort(reverse=True)

        for i in range(min(k, len(upgraded_edges))):
            s, u, v = upgraded_edges[i]
            mst_strength = max(mst_strength, s)

        return mst_strength
