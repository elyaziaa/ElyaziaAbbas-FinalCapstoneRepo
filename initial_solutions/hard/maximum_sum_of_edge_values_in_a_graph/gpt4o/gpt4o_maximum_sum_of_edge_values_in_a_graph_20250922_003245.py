class Solution:
    def maxScore(self, n, edges):
        from collections import defaultdict
        graph = defaultdict(list)
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        
        degree = [0] * n
        for u, v in edges:
            degree[u] += 1
            degree[v] += 1
        
        values = sorted(range(1, n + 1), reverse=True)
        node_values = [0] * n
        
        nodes_by_degree = sorted(range(n), key=lambda x: degree[x], reverse=True)
        
        for i, node in enumerate(nodes_by_degree):
            node_values[node] = values[i]
        
        max_score = 0
        for u, v in edges:
            max_score += node_values[u] * node_values[v]
        
        return max_score