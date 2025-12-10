class Solution:
    def solve(self, nums, queries):
        def popcount_depth(x):
            depth = 0
            while x != 1:
                x = bin(x).count('1')
                depth += 1
            return depth

        n = len(nums)
        popcount_depths = [popcount_depth(num) for num in nums]
        result = []

        for query in queries:
            if query[0] == 1:
                _, l, r, k = query
                count = sum(1 for j in range(l, r + 1) if popcount_depths[j] == k)
                result.append(count)
            elif query[0] == 2:
                _, idx, val = query
                nums[idx] = val
                popcount_depths[idx] = popcount_depth(val)

        return result
