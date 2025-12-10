class Solution:
    def solve(self, n, k):
        def popcount(x):
            count = 0
            while x:
                count += x & 1
                x >>= 1
            return count
        
        def popcount_depth(x):
            count = 0
            while x != 1:
                x = popcount(x)
                count += 1
            return count
        
        def count_numbers_with_popcount_depth(n, k):
            count = 0
            for i in range(1, n+1):
                if popcount_depth(i) == k:
                    count += 1
            return count
        
        return count_numbers_with_popcount_depth(n, k)