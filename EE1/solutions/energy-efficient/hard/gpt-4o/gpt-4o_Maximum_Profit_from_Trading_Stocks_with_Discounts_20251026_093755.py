class Solution:
    def solve(self, n, present, future, hierarchy, budget):
        from collections import defaultdict, deque

        # Create adjacency list for hierarchy
        tree = defaultdict(list)
        for u, v in hierarchy:
            tree[u].append(v)

        # Calculate profits and discounted prices
        profits = [future[i] - present[i] for i in range(n)]
        discounted_present = present[:]
        
        # BFS to apply discounts
        queue = deque([1])
        visited = set()
        
        while queue:
            boss = queue.popleft()
            visited.add(boss)
            for emp in tree[boss]:
                if boss in visited:
                    discounted_present[emp - 1] = present[emp - 1] // 2
                queue.append(emp)

        # Create items list with (profit, cost)
        items = [(profits[i], discounted_present[i]) for i in range(n)]

        # Knapsack DP to maximize profit within budget
        dp = [0] * (budget + 1)
        
        for profit, cost in items:
            for b in range(budget, cost - 1, -1):
                dp[b] = max(dp[b], dp[b - cost] + profit)
        
        return max(dp)
