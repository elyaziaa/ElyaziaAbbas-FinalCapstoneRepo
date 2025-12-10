class Solution:
    def minOperations(self, s, k):
        n = len(s)
        if k > n:
            return -1
        
        zero_count = s.count('0')
        if zero_count == 0:
            return 0
        
        if zero_count % k == 0:
            return zero_count // k
        else:
            return zero_count // k + 1