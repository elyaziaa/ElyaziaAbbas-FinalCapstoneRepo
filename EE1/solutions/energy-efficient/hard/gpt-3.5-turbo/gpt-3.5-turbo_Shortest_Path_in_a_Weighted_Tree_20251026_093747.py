class Solution:
    def solve(self, n, edges, queries):
        graph = {}
        for u, v, w in edges:
            if u not in graph:
                graph[u] = {}
            if v not in graph:
                graph[v] = {}
            graph[u][v] = w
            graph[v][u] = w

        distances = {1: 0}
        stack = [(1, 0)]
        while stack:
            node, dist = stack.pop()
            for neighbor, weight in graph[node].items():
                if neighbor not in distances:
                    distances[neighbor] = dist + weight
                    stack.append((neighbor, dist + weight))

        result = []
        for query in queries:
            if query[0] == 1:
                u, v, w = query[1], query[2], query[3]
                graph[u][v] = w
                graph[v][u] = w
            elif query[0] == 2:
                x = query[1]
                result.append(distances[x])

        return result