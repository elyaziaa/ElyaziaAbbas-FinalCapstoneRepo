class Solution:
    def popcountDepth(self, n, k):
        def popcount(x):
            return bin(x).count('1')
        
        def depth(x):
            d = 0
            while x != 1:
                x = popcount(x)
                d += 1
            return d
        
        count = 0
        for x in range(1, n + 1):
            if depth(x) == k:
                count += 1
        
        return count