class Solution:
    def minimumWeight(self, edges, queries):
        def dfs(node, parent):
            total_weight = 0
            for child, weight in tree[node]:
                if child != parent:
                    total_weight += dfs(child, node) + weight
            subtree_weights[node] = total_weight
            return total_weight
        
        def find_path_weight(src1, src2, dest):
            return subtree_weights[src1] + subtree_weights[src2] - 2 * subtree_weights[lca(src1, src2)] + subtree_weights[dest]
        
        def lca(u, v):
            while u != v:
                if depth[u] > depth[v]:
                    u = parent[u]
                else:
                    v = parent[v]
            return u
        
        tree = collections.defaultdict(list)
        for u, v, w in edges:
            tree[u].append((v, w))
            tree[v].append((u, w))
        
        n = len(edges) + 1
        parent = [-1] * n
        depth = [0] * n
        subtree_weights = [0] * n
        
        stack = [(0, -1, 0)]
        while stack:
            node, par, dep = stack.pop()
            parent[node] = par
            depth[node] = dep
            for child, _ in tree[node]:
                if child != par:
                    stack.append((child, node, dep + 1))
        
        dfs(0, -1)
        
        result = []
        for src1, src2, dest in queries:
            result.append(find_path_weight(src1, src2, dest))
        
        return result