class Solution:
    def minMaxSubarraySum(self, nums, k):
        from collections import deque
        
        def sum_of_min_max(nums, k):
            n = len(nums)
            min_deque = deque()
            max_deque = deque()
            total_sum = 0
            
            for i in range(n):
                while min_deque and min_deque[0] <= i - k:
                    min_deque.popleft()
                while max_deque and max_deque[0] <= i - k:
                    max_deque.popleft()
                
                while min_deque and nums[min_deque[-1]] >= nums[i]:
                    min_deque.pop()
                while max_deque and nums[max_deque[-1]] <= nums[i]:
                    max_deque.pop()
                
                min_deque.append(i)
                max_deque.append(i)
                
                for j in range(i, max(-1, i - k), -1):
                    min_val = nums[min_deque[0]]
                    max_val = nums[max_deque[0]]
                    total_sum += min_val + max_val
            
            return total_sum
        
        return sum_of_min_max(nums, k)