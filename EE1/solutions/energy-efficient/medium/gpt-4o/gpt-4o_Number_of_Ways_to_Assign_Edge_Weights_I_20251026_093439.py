class Solution:
    def solve(self, edges):
        MOD = 10**9 + 7
        
        from collections import defaultdict, deque
        
        # Build the adjacency list for the tree
        tree = defaultdict(list)
        for u, v in edges:
            tree[u].append(v)
            tree[v].append(u)
        
        # BFS to find the maximum depth and the path to one of the deepest nodes
        def bfs(root):
            queue = deque([(root, 0)])
            visited = set()
            max_depth = 0
            deepest_node = root
            parent = {root: None}
            
            while queue:
                node, depth = queue.popleft()
                visited.add(node)
                
                if depth > max_depth:
                    max_depth = depth
                    deepest_node = node
                
                for neighbor in tree[node]:
                    if neighbor not in visited:
                        parent[neighbor] = node
                        queue.append((neighbor, depth + 1))
            
            # Reconstruct the path from root to the deepest node
            path = []
            current = deepest_node
            while current is not None:
                path.append(current)
                current = parent[current]
            path.reverse()
            
            return path
        
        # Get the path to one of the deepest nodes
        path = bfs(1)
        
        # Number of edges in the path
        path_length = len(path) - 1
        
        # Calculate the number of ways to assign weights such that the total cost is odd
        # We need an odd number of 1s in the path
        # Total ways to assign weights: 2^path_length
        # Ways to assign weights such that the cost is odd: 2^(path_length - 1)
        return pow(2, path_length - 1, MOD)
