class Solution:
    def minSensors(self, n, m, k):
        if k >= max(n, m) - 1:
            return 1
        elif k == 0:
            return n * m
        else:
            return ((n + k - 1) // (2 * k + 1)) * ((m + k - 1) // (2 * k + 1))