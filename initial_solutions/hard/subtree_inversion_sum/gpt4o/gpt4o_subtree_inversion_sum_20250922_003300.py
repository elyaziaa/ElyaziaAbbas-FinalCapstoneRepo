class Solution:
    def subtreeInversionSum(self, edges, nums, k):
        from collections import defaultdict, deque

        def dfs(node, parent):
            subtree_sum = nums[node]
            for neighbor in tree[node]:
                if neighbor != parent:
                    subtree_sum += dfs(neighbor, node)
            subtree_sums[node] = subtree_sum
            return subtree_sum

        def can_invert(node, parent, depth):
            if depth >= k:
                return True
            for neighbor in tree[node]:
                if neighbor != parent:
                    if not can_invert(neighbor, node, depth + 1):
                        return False
            return False

        def apply_inversion(node, parent):
            nums[node] = -nums[node]
            for neighbor in tree[node]:
                if neighbor != parent:
                    apply_inversion(neighbor, node)

        n = len(nums)
        tree = defaultdict(list)
        for u, v in edges:
            tree[u].append(v)
            tree[v].append(u)

        subtree_sums = [0] * n
        dfs(0, -1)

        max_sum = sum(nums)
        queue = deque([(0, -1, 0)])
        while queue:
            node, parent, depth = queue.popleft()
            if can_invert(node, parent, 0):
                apply_inversion(node, parent)
                max_sum = max(max_sum, sum(nums))
            for neighbor in tree[node]:
                if neighbor != parent:
                    queue.append((neighbor, node, depth + 1))

        return max_sum