class Solution:
    def minCuttingCost(self, n, m, k):
        def min_cost_to_fit(length):
            if length <= k:
                return 0
            min_cost = float('inf')
            for i in range(1, length):
                if i <= k and length - i <= k:
                    min_cost = min(min_cost, i * (length - i))
            return min_cost

        if n <= k and m <= k:
            return 0
        if n <= k:
            return min_cost_to_fit(m)
        if m <= k:
            return min_cost_to_fit(n)
        return min(min_cost_to_fit(n) + min_cost_to_fit(m), min_cost_to_fit(n + m))