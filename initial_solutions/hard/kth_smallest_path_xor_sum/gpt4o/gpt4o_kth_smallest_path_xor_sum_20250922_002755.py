class Solution:
    def kthSmallest(self, par, vals, queries):
        from collections import defaultdict, deque
        
        n = len(vals)
        tree = defaultdict(list)
        for i in range(1, n):
            tree[par[i]].append(i)
        
        path_xor = [0] * n
        def dfs(node, xor_sum):
            path_xor[node] = xor_sum ^ vals[node]
            for child in tree[node]:
                dfs(child, path_xor[node])
        
        dfs(0, 0)
        
        def get_subtree_xors(root):
            queue = deque([root])
            subtree_xors = set()
            while queue:
                node = queue.popleft()
                subtree_xors.add(path_xor[node])
                for child in tree[node]:
                    queue.append(child)
            return sorted(subtree_xors)
        
        result = []
        for u, k in queries:
            narvetholi = get_subtree_xors(u)
            if len(narvetholi) < k:
                result.append(-1)
            else:
                result.append(narvetholi[k - 1])
        
        return result