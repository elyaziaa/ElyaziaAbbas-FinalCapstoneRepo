class Solution:
    def maxContainers(self, n, w, maxWeight):
        total_weight = n * n * w
        return min(total_weight // maxWeight, n * n)