class Solution:
    def solve(self, edges, nums):
        from collections import defaultdict, deque

        def dfs(node, parent):
            nonlocal max_length, min_nodes
            seen = {}
            stack = [(node, parent, 0, 0, seen)]
            while stack:
                u, p, length, nodes, seen = stack.pop()
                if nums[u] in seen:
                    if seen[nums[u]] == 1:
                        seen[nums[u]] += 1
                    else:
                        continue
                else:
                    seen[nums[u]] = 1

                if length > max_length:
                    max_length = length
                    min_nodes = nodes
                elif length == max_length:
                    min_nodes = min(min_nodes, nodes)

                for v, l in graph[u]:
                    if v != p:
                        stack.append((v, u, length + l, nodes + 1, seen.copy()))

        graph = defaultdict(list)
        for u, v, l in edges:
            graph[u].append((v, l))
            graph[v].append((u, l))

        max_length = 0
        min_nodes = float('inf')
        dfs(0, -1)
        return [max_length, min_nodes]
