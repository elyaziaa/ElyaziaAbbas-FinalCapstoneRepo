class Solution:
    def longestSpecialPath(self, edges, nums):
        from collections import defaultdict, deque

        n = len(nums)
        graph = defaultdict(list)
        for u, v, length in edges:
            graph[u].append((v, length))
            graph[v].append((u, length))

        def dfs(node, parent):
            max_length = 0
            min_nodes = float('inf')
            path_lengths = []
            path_nodes = []

            for neighbor, length in graph[node]:
                if neighbor == parent:
                    continue
                sub_length, sub_nodes = dfs(neighbor, node)
                path_lengths.append(sub_length + length)
                path_nodes.append(sub_nodes + 1)

            if not path_lengths:
                return 0, 1

            max_length = max(path_lengths)
            min_nodes = min(path_nodes[i] for i in range(len(path_lengths)) if path_lengths[i] == max_length)

            for i in range(len(path_lengths)):
                for j in range(i + 1, len(path_lengths)):
                    if nums[node] == nums[graph[node][i][0]] or nums[node] == nums[graph[node][j][0]]:
                        continue
                    if path_lengths[i] + path_lengths[j] > max_length:
                        max_length = path_lengths[i] + path_lengths[j]
                        min_nodes = path_nodes[i] + path_nodes[j] - 1
                    elif path_lengths[i] + path_lengths[j] == max_length:
                        min_nodes = min(min_nodes, path_nodes[i] + path_nodes[j] - 1)

            return max_length, min_nodes

        result = dfs(0, -1)
        return [result[0], result[1]]