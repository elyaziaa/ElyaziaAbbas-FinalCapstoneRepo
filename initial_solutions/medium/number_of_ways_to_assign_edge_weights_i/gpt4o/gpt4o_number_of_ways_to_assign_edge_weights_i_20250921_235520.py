class Solution:
    def assignEdgeWeights(self, edges):
        from collections import defaultdict, deque
        
        MOD = 10**9 + 7
        
        # Build the tree as an adjacency list
        tree = defaultdict(list)
        for u, v in edges:
            tree[u].append(v)
            tree[v].append(u)
        
        # BFS to find the maximum depth and the node at that depth
        max_depth = 0
        max_depth_nodes = []
        queue = deque([(1, 0)])  # (node, depth)
        visited = set()
        
        while queue:
            node, depth = queue.popleft()
            if depth > max_depth:
                max_depth = depth
                max_depth_nodes = [node]
            elif depth == max_depth:
                max_depth_nodes.append(node)
            
            visited.add(node)
            for neighbor in tree[node]:
                if neighbor not in visited:
                    queue.append((neighbor, depth + 1))
        
        # Choose any node at maximum depth, say the first one
        x = max_depth_nodes[0]
        
        # Find the path from root (1) to node x
        path = []
        parent = {1: None}
        queue = deque([1])
        visited = set()
        
        while queue:
            node = queue.popleft()
            visited.add(node)
            for neighbor in tree[node]:
                if neighbor not in visited:
                    parent[neighbor] = node
                    queue.append(neighbor)
        
        # Backtrack from x to root to find the path
        while x is not None:
            path.append(x)
            x = parent[x]
        
        path.reverse()
        
        # Number of edges in the path
        path_length = len(path) - 1
        
        # Calculate the number of ways to assign weights such that the total cost is odd
        # We need an odd number of 1s in the path
        # Total ways to assign weights: 2^path_length
        # Ways to assign weights such that the cost is odd: 2^(path_length - 1)
        return pow(2, path_length - 1, MOD)