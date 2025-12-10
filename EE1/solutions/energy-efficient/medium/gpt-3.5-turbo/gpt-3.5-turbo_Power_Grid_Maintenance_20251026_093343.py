class Solution:
    def power_grid_maintenance(self, c, connections, queries):
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            root_x = find(x)
            root_y = find(y)
            if root_x != root_y:
                parent[root_x] = root_y

        parent = {i: i for i in range(1, c + 1)}
        online = set(parent.keys())
        res = []

        for u, v in connections:
            union(u, v)

        for query in queries:
            if query[0] == 1:
                station = query[1]
                if station in online:
                    res.append(station)
                else:
                    root = find(station)
                    res.append(min([s for s in online if find(s) == root]))
            else:
                offline_station = query[1]
                online.discard(offline_station)

        return res