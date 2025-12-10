class Solution:
    def minTime(self, n, edges, k):
        def find(parent, i):
            if parent[i] == i:
                return i
            return find(parent, parent[i])

        def union(parent, rank, x, y):
            x_root = find(parent, x)
            y_root = find(parent, y)

            if x_root != y_root:
                if rank[x_root] < rank[y_root]:
                    parent[x_root] = y_root
                elif rank[x_root] > rank[y_root]:
                    parent[y_root] = x_root
                else:
                    parent[y_root] = x_root
                    rank[x_root] += 1

        edges.sort(key=lambda x: x[2])
        parent = [i for i in range(n)]
        rank = [0] * n
        components = n
        min_time = 0

        for edge in edges:
            if components <= k:
                break

            u, v, time = edge
            if find(parent, u) != find(parent, v):
                union(parent, rank, u, v)
                components -= 1
                min_time = time

        return min_time