class Solution:
    def treeQueries(self, n, edges, queries):
        from collections import defaultdict, deque
        
        # Build the adjacency list
        graph = defaultdict(list)
        edge_map = {}
        for u, v, w in edges:
            graph[u].append((v, w))
            graph[v].append((u, w))
            edge_map[(u, v)] = w
            edge_map[(v, u)] = w
        
        # Function to perform BFS and calculate distances from root
        def bfs(root):
            dist = [-1] * (n + 1)
            dist[root] = 0
            queue = deque([root])
            while queue:
                node = queue.popleft()
                for neighbor, weight in graph[node]:
                    if dist[neighbor] == -1:
                        dist[neighbor] = dist[node] + weight
                        queue.append(neighbor)
            return dist
        
        # Initial BFS to calculate distances from root
        distances = bfs(1)
        
        # Process queries
        answer = []
        for query in queries:
            if query[0] == 1:
                # Update query
                _, u, v, w_prime = query
                # Update the edge weight
                edge_map[(u, v)] = w_prime
                edge_map[(v, u)] = w_prime
                # Update the graph
                for i, (neighbor, weight) in enumerate(graph[u]):
                    if neighbor == v:
                        graph[u][i] = (v, w_prime)
                for i, (neighbor, weight) in enumerate(graph[v]):
                    if neighbor == u:
                        graph[v][i] = (u, w_prime)
                # Recalculate distances from root
                distances = bfs(1)
            elif query[0] == 2:
                # Distance query
                _, x = query
                answer.append(distances[x])
        
        return answer