class Solution:
    def minTime(self, n, edges, k):
        def find(parent, i):
            if parent[i] == i:
                return i
            return find(parent, parent[i])

        def union(parent, rank, x, y):
            x_root = find(parent, x)
            y_root = find(parent, y)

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

        for edge in edges:
            if components == k:
                break
            u, v, time = edge
            x = find(parent, u)
            y = find(parent, v)
            if x != y:
                union(parent, rank, x, y)
                components -= 1

        return edge[2] if components == k else 0