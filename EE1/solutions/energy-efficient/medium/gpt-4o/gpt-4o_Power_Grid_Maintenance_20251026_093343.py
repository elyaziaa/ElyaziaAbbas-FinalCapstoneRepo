class Solution:
    def solve(self, c, connections, queries):
        parent = list(range(c + 1))
        rank = [0] * (c + 1)
        online = [True] * (c + 1)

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

        for u, v in connections:
            union(u, v)

        grid_min_online = {}
        for i in range(1, c + 1):
            root = find(i)
            if online[i]:
                if root not in grid_min_online:
                    grid_min_online[root] = i
                else:
                    grid_min_online[root] = min(grid_min_online[root], i)

        result = []
        for query in queries:
            q_type, x = query
            if q_type == 1:
                if online[x]:
                    result.append(x)
                else:
                    root = find(x)
                    if root in grid_min_online:
                        result.append(grid_min_online[root])
                    else:
                        result.append(-1)
            elif q_type == 2:
                if online[x]:
                    online[x] = False
                    root = find(x)
                    if root in grid_min_online and grid_min_online[root] == x:
                        del grid_min_online[root]
                        for i in range(1, c + 1):
                            if online[i] and find(i) == root:
                                grid_min_online[root] = i
                                break

        return result
