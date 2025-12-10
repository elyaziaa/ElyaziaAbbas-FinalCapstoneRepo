class Solution:
    def solve(self, nums):
        n, k = nums
        def popcount(x):
            return bin(x).count('1')

        def popcount_depth(x):
            depth = 0
            while x != 1:
                x = popcount(x)
                depth += 1
            return depth

        count = 0
        for x in range(1, n + 1):
            if popcount_depth(x) == k:
                count += 1
        return count
