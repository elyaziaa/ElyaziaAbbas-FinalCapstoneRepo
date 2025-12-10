class Solution:
    def solve(self, edges, nums, k):
        from collections import defaultdict, deque
        
        n = len(nums)
        tree = defaultdict(list)
        for u, v in edges:
            tree[u].append(v)
            tree[v].append(u)
        
        def dfs(node, parent):
            subtree_sum = nums[node]
            for neighbor in tree[node]:
                if neighbor != parent:
                    subtree_sum += dfs(neighbor, node)
            subtree_sums[node] = subtree_sum
            return subtree_sum
        
        subtree_sums = [0] * n
        dfs(0, -1)
        
        def bfs():
            queue = deque([(0, 0)])
            visited = [-1] * n
            visited[0] = 0
            while queue:
                node, dist = queue.popleft()
                for neighbor in tree[node]:
                    if visited[neighbor] == -1:
                        visited[neighbor] = dist + 1
                        queue.append((neighbor, dist + 1))
            return visited
        
        distances = bfs()
        
        def can_invert(node):
            for i in range(n):
                if inverted[i] and (distances[i] - distances[node] < k or distances[node] - distances[i] < k):
                    return False
            return True
        
        inverted = [False] * n
        max_sum = sum(nums)
        
        for node in range(n):
            if subtree_sums[node] < 0 and can_invert(node):
                inverted[node] = True
                max_sum += 2 * abs(subtree_sums[node])
        
        return max_sum
