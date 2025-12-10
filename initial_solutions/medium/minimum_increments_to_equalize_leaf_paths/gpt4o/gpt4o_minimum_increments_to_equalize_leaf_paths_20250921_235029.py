class Solution:
    def minIncrease(self, n, edges, cost):
        from collections import defaultdict
        
        tree = defaultdict(list)
        for u, v in edges:
            tree[u].append(v)
            tree[v].append(u)
        
        def dfs(node, parent):
            if len(tree[node]) == 1 and node != 0:
                return cost[node], 0
            
            max_score = 0
            total_increments = 0
            for neighbor in tree[node]:
                if neighbor == parent:
                    continue
                path_score, increments = dfs(neighbor, node)
                max_score = max(max_score, path_score)
                total_increments += increments
            
            total_increments += sum(max_score - dfs(neighbor, node)[0] for neighbor in tree[node] if neighbor != parent)
            return max_score + cost[node], total_increments
        
        return dfs(0, -1)[1]