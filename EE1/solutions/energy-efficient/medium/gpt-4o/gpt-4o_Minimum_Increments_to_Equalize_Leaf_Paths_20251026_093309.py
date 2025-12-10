class Solution:
    def solve(self, n, edges, cost):
        from collections import defaultdict, deque
        
        # Build the tree as an adjacency list
        tree = defaultdict(list)
        for u, v in edges:
            tree[u].append(v)
            tree[v].append(u)
        
        # Find all leaf nodes
        leaves = []
        for node in range(n):
            if len(tree[node]) == 1 and node != 0:
                leaves.append(node)
        
        # BFS to calculate the path cost from root to each leaf
        path_cost = [0] * n
        visited = [False] * n
        queue = deque([(0, cost[0])])
        visited[0] = True
        
        while queue:
            node, current_cost = queue.popleft()
            path_cost[node] = current_cost
            for neighbor in tree[node]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    queue.append((neighbor, current_cost + cost[neighbor]))
        
        # Find the maximum path cost among all root-to-leaf paths
        max_path_cost = max(path_cost[leaf] for leaf in leaves)
        
        # Calculate the minimum number of nodes to increase
        min_increments = 0
        for leaf in leaves:
            current = leaf
            while current != 0:
                parent = next(neighbor for neighbor in tree[current] if path_cost[neighbor] < path_cost[current])
                if path_cost[leaf] < max_path_cost:
                    min_increments += 1
                    path_cost[leaf] += max_path_cost - path_cost[leaf]
                current = parent
        
        return min_increments
