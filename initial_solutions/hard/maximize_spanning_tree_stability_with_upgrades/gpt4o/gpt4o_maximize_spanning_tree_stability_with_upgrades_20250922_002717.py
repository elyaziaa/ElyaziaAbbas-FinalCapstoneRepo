class Solution:
    def maxStability(self, n, edges, k):
        def find(parent, x):
            if parent[x] != x:
                parent[x] = find(parent, parent[x])
            return parent[x]

        def union(parent, rank, x, y):
            rootX = find(parent, x)
            rootY = find(parent, y)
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

        parent = list(range(n))
        rank = [0] * n
        mst_edges = []
        for s, u, v in must_edges:
            if union(parent, rank, u, v):
                mst_edges.append((s, u, v))

        if len(mst_edges) != len(must_edges):
            return -1

        optional_edges.sort(reverse=True, key=lambda x: x[0])
        max_stability = 0
        for s, u, v in optional_edges:
            if union(parent, rank, u, v):
                mst_edges.append((s, u, v))
                max_stability = max(max_stability, s)

        if len(mst_edges) != n - 1:
            return -1

        optional_edges.sort(reverse=True, key=lambda x: x[0] * 2)
        for s, u, v in optional_edges:
            if k > 0 and union(parent, rank, u, v):
                max_stability = max(max_stability, s * 2)
                k -= 1

        return max_stability