class Solution:
    def assignEdgeWeights(self, edges, queries):
        from collections import defaultdict, deque
        
        MOD = 10**9 + 7
        
        # Build the tree as an adjacency list
        tree = defaultdict(list)
        for u, v in edges:
            tree[u].append(v)
            tree[v].append(u)
        
        # BFS to find the depth of each node from the root (node 1)
        depth = {}
        parent = {}
        queue = deque([1])
        depth[1] = 0
        parent[1] = None
        
        while queue:
            node = queue.popleft()
            for neighbor in tree[node]:
                if neighbor not in depth:
                    depth[neighbor] = depth[node] + 1
                    parent[neighbor] = node
                    queue.append(neighbor)
        
        # Function to find the LCA of two nodes
        def find_lca(u, v):
            if depth[u] < depth[v]:
                u, v = v, u
            # Bring u and v to the same depth
            while depth[u] > depth[v]:
                u = parent[u]
            while u != v:
                u = parent[u]
                v = parent[v]
            return u
        
        # Process each query
        answer = []
        for u, v in queries:
            if u == v:
                answer.append(0)
                continue
            
            lca = find_lca(u, v)
            path_length = depth[u] + depth[v] - 2 * depth[lca]
            
            # Number of ways to assign weights such that the path cost is odd
            if path_length % 2 == 0:
                # If path length is even, half of the combinations will be odd
                answer.append(pow(2, path_length - 1, MOD))
            else:
                # If path length is odd, half of the combinations will be odd
                answer.append(pow(2, path_length - 1, MOD))
        
        return answer