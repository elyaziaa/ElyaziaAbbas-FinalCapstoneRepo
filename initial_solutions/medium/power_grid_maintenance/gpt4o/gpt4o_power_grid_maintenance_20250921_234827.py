class Solution:
    def processQueries(self, c, connections, queries):
        from collections import defaultdict, deque

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            rootX = find(x)
            rootY = find(y)
            if rootX != rootY:
                if rootX < rootY:
                    parent[rootY] = rootX
                else:
                    parent[rootX] = rootY

        parent = list(range(c + 1))
        for u, v in connections:
            union(u, v)

        online = set(range(1, c + 1))
        results = []

        for query in queries:
            if query[0] == 1:
                x = query[1]
                if x in online:
                    results.append(x)
                else:
                    root = find(x)
                    min_online = float('inf')
                    for station in online:
                        if find(station) == root:
                            min_online = min(min_online, station)
                    results.append(min_online if min_online != float('inf') else -1)
            elif query[0] == 2:
                x = query[1]
                if x in online:
                    online.remove(x)

        return results