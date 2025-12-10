class Solution:
    def minOperations(self, nums, x, k):
        from collections import defaultdict
        import heapq

        def min_cost_to_make_equal(subarray):
            freq = defaultdict(int)
            for num in subarray:
                freq[num] += 1
            max_freq = max(freq.values())
            target_value = max(freq, key=freq.get)
            cost = sum(abs(num - target_value) for num in subarray)
            return cost

        n = len(nums)
        min_operations = float('inf')

        for start in range(n - k * x + 1):
            total_cost = 0
            for i in range(k):
                subarray = nums[start + i * x:start + (i + 1) * x]
                total_cost += min_cost_to_make_equal(subarray)
            min_operations = min(min_operations, total_cost)

        return min_operations