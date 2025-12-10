class Solution:
    def minOperations(self, s: str, k: int):
        n = len(s)
        min_ops = float('inf')
        
        for i in range(n - k + 1):
            ops = 0
            for j in range(i, i + k):
                if s[j] == '0':
                    ops += 1
            min_ops = min(min_ops, ops)
        
        return min_ops if min_ops != float('inf') else -1