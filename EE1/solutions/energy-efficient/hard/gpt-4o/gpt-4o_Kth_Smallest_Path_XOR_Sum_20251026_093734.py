class Solution:
    def solve(self, par, vals, queries):
        from collections import defaultdict, deque
        
        n = len(vals)
        children = defaultdict(list)
        for i in range(1, n):
            children[par[i]].append(i)
        
        path_xor = [0] * n
        def dfs(node, current_xor):
            path_xor[node] = current_xor ^ vals[node]
            for child in children[node]:
                dfs(child, path_xor[node])
        
        dfs(0, 0)
        
        subtree_nodes = defaultdict(list)
        def collect_subtree_nodes(node):
            queue = deque([node])
            while queue:
                current = queue.popleft()
                subtree_nodes[node].append(current)
                for child in children[current]:
                    queue.append(child)
        
        for i in range(n):
            collect_subtree_nodes(i)
        
        results = []
        for u, k in queries:
            distinct_xors = set(path_xor[node] for node in subtree_nodes[u])
            sorted_xors = sorted(distinct_xors)
            if len(sorted_xors) < k:
                results.append(-1)
            else:
                results.append(sorted_xors[k - 1])
        
        return results
