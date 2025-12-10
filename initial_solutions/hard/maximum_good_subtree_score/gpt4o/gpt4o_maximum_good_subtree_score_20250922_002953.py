class Solution:
    def goodSubtreeSum(self, vals, par):
        from collections import defaultdict
        
        MOD = 10**9 + 7
        
        def get_digits(num):
            return set(str(num))
        
        def dfs(node):
            digits = get_digits(vals[node])
            score = vals[node]
            for child in tree[node]:
                child_digits, child_score = dfs(child)
                if digits.isdisjoint(child_digits):
                    digits.update(child_digits)
                    score += child_score
            maxScore[node] = score
            return digits, score
        
        n = len(vals)
        tree = defaultdict(list)
        for i in range(1, n):
            tree[par[i]].append(i)
        
        maxScore = [0] * n
        dfs(0)
        
        return sum(maxScore) % MOD