class Solution:
    def minSensors(self, n, m, k):
        return ((n + 2 * k) // (2 * k + 1)) * ((m + 2 * k) // (2 * k + 1))