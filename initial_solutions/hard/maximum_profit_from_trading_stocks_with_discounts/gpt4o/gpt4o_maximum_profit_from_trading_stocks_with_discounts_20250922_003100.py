class Solution:
    def maxProfit(self, n, present, future, hierarchy, budget):
        from collections import defaultdict
        import heapq

        tree = defaultdict(list)
        for u, v in hierarchy:
            tree[u].append(v)

        def dfs(employee, boss_bought):
            cost = present[employee - 1]
            profit = future[employee - 1] - cost
            if boss_bought:
                cost = cost // 2
                profit = future[employee - 1] - cost

            options = [(cost, profit)]
            for subordinate in tree[employee]:
                sub_options = dfs(subordinate, True)
                for sub_cost, sub_profit in sub_options:
                    options.append((cost + sub_cost, profit + sub_profit))
                sub_options = dfs(subordinate, False)
                for sub_cost, sub_profit in sub_options:
                    options.append((sub_cost, sub_profit))

            return options

        all_options = dfs(1, False)
        max_profit = 0
        for cost, profit in all_options:
            if cost <= budget:
                max_profit = max(max_profit, profit)

        return max_profit