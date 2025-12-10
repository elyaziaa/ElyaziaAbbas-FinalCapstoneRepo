class Solution:
    def maxContainers(self, n, w, maxWeight):
        total_cells = n * n
        max_containers_by_weight = maxWeight // w
        return min(total_cells, max_containers_by_weight)