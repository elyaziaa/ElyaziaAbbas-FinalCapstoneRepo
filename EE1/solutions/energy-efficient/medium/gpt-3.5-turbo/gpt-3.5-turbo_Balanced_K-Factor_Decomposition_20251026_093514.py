class Solution:
    def solve(self, n, k):
        if k == 1:
            return [n]
        
        res = [1] * k
        for i in range(k):
            res[i] = n // k
        
        remaining = n % k
        for i in range(remaining):
            res[i] += 1
        
        return res