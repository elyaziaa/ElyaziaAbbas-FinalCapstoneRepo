class Solution:
    def solve(self, vals, par):
        MOD = 10**9 + 7
        n = len(vals)
        
        # Build the tree as an adjacency list
        tree = [[] for _ in range(n)]
        for child in range(1, n):
            parent = par[child]
            tree[parent].append(child)
        
        def get_digits_set(value):
            return set(str(value))
        
        def dfs(node):
            # Initialize the max score for this node
            max_score = vals[node]
            # Get the digits set for this node
            node_digits = get_digits_set(vals[node])
            
            # Traverse all children
            for child in tree[node]:
                child_score, child_digits = dfs(child)
                
                # Check if we can combine this child's subtree with the current node
                if node_digits.isdisjoint(child_digits):
                    # Combine the scores and digits
                    max_score += child_score
                    node_digits.update(child_digits)
            
            return max_score, node_digits
        
        total_max_score = 0
        for node in range(n):
            score, _ = dfs(node)
            total_max_score = (total_max_score + score) % MOD
        
        return total_max_score
