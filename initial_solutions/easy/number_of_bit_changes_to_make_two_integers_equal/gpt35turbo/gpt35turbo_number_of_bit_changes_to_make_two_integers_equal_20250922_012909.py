class Solution:
    def minChanges(self, n, k):
        if bin(n).count('1') < bin(k).count('1'):
            return -1
        return bin(n ^ k).count('1')