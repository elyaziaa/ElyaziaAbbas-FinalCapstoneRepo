class Solution:
    def solve(self, n, edges, queries):
        from collections import defaultdict, deque
        
        # Build the graph from edges
        graph = defaultdict(list)
        edge_map = {}
        for u, v, w in edges:
            graph[u].append((v, w))
            graph[v].append((u, w))
            edge_map[(u, v)] = edge_map[(v, u)] = w
        
        # Function to calculate shortest path from root to all nodes using BFS
        def calculate_distances():
            distances = [-1] * (n + 1)
            distances[1] = 0
            queue = deque([1])
            while queue:
                node = queue.popleft()
                for neighbor, weight in graph[node]:
                    if distances[neighbor] == -1:
                        distances[neighbor] = distances[node] + weight
                        queue.append(neighbor)
            return distances
        
        # Initial calculation of distances from root
        distances = calculate_distances()
        
        # Process each query
        result = []
        for query in queries:
            if query[0] == 1:
                # Update query
                _, u, v, new_weight = query
                # Update the edge weight in the graph
                for i, (neighbor, weight) in enumerate(graph[u]):
                    if neighbor == v:
                        graph[u][i] = (v, new_weight)
                for i, (neighbor, weight) in enumerate(graph[v]):
                    if neighbor == u:
                        graph[v][i] = (u, new_weight)
                # Update the edge_map
                edge_map[(u, v)] = edge_map[(v, u)] = new_weight
                # Recalculate distances
                distances = calculate_distances()
            elif query[0] == 2:
                # Shortest path query
                _, x = query
                result.append(distances[x])
        
        return result
