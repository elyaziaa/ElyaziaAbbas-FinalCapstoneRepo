class Solution:
    def minCuttingCost(self, n, m, k):
        if n <= k and m <= k:
            return 0
        elif n > m:
            n, m = m, n
        
        if n <= k:
            return m - k
        else:
            return (n // k) * k + self.minCuttingCost(n % k, m, k)