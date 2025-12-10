class Solution:
    def minChanges(self, n, k):
        if n < k:
            return -1
        changes = 0
        while n > 0 or k > 0:
            if (n & 1) == 1 and (k & 1) == 0:
                changes += 1
            elif (n & 1) == 0 and (k & 1) == 1:
                return -1
            n >>= 1
            k >>= 1
        return changes