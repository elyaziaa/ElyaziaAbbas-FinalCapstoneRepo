class Solution:
    def solve(self, n, edges, queries):
        from collections import defaultdict, deque

        # Build the tree as an adjacency list with weights
        tree = defaultdict(list)
        for u, v, w in edges:
            tree[u].append((v, w))
            tree[v].append((u, w))

        # Precompute parent and depth using BFS
        parent = [-1] * n
        depth = [0] * n
        weight_to_parent = [0] * n
        queue = deque([0])
        visited = [False] * n
        visited[0] = True

        while queue:
            node = queue.popleft()
            for neighbor, weight in tree[node]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    parent[neighbor] = node
                    depth[neighbor] = depth[node] + 1
                    weight_to_parent[neighbor] = weight
                    queue.append(neighbor)

        # Function to find LCA of two nodes
        def find_lca(u, v):
            if depth[u] < depth[v]:
                u, v = v, u
            while depth[u] > depth[v]:
                u = parent[u]
            while u != v:
                u = parent[u]
                v = parent[v]
            return u

        # Function to calculate the path weight and find the weighted median
        def find_weighted_median(u, v):
            lca = find_lca(u, v)
            path_weight = 0
            path = []

            # Collect path from u to LCA
            current = u
            while current != lca:
                path.append((current, weight_to_parent[current]))
                path_weight += weight_to_parent[current]
                current = parent[current]

            # Collect path from v to LCA
            current = v
            path_v = []
            while current != lca:
                path_v.append((current, weight_to_parent[current]))
                path_weight += weight_to_parent[current]
                current = parent[current]

            # Add LCA to path
            path.append((lca, 0))
            path.extend(reversed(path_v))

            # Find the weighted median
            half_weight = path_weight / 2
            current_weight = 0
            for node, weight in path:
                current_weight += weight
                if current_weight >= half_weight:
                    return node

        # Process each query
        result = []
        for u, v in queries:
            result.append(find_weighted_median(u, v))

        return result
