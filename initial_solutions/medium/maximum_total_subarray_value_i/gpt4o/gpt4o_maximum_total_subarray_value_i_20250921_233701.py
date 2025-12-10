class Solution:
    def maxTotalValue(self, nums, k):
        from collections import deque
        
        def max_min_diff(l, r):
            max_deque = deque()
            min_deque = deque()
            for i in range(l, r + 1):
                while max_deque and nums[max_deque[-1]] <= nums[i]:
                    max_deque.pop()
                while min_deque and nums[min_deque[-1]] >= nums[i]:
                    min_deque.pop()
                max_deque.append(i)
                min_deque.append(i)
            return nums[max_deque[0]] - nums[min_deque[0]]
        
        n = len(nums)
        max_value = 0
        for l in range(n):
            for r in range(l, n):
                max_value = max(max_value, max_min_diff(l, r))
        
        return max_value * k