class Solution:
    def maxStability(self, n, edges, k):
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
        upgrades = 0
        result = 0

        for edge in edges:
            u, v, s, must = edge
            u_root = find(parent, u)
            v_root = find(parent, v)

            if u_root != v_root:
                if must == 1:
                    result = max(result, s)
                else:
                    if upgrades < k:
                        result = max(result, s)
                        upgrades += 1
                        s *= 2
                    else:
                        result = max(result, s)

                union(parent, rank, u_root, v_root)

        if len(set(find(parent, i) for i in range(n))) > 1:
            return -1

        return result