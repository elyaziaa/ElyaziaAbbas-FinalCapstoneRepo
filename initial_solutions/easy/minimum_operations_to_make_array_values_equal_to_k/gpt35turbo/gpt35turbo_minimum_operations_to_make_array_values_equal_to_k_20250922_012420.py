class Solution:
    def minOperations(self, nums, k: int):
        nums.sort()
        n = len(nums)
        prefix_sum = [0] * (n + 1)
        for i in range(1, n + 1):
            prefix_sum[i] = prefix_sum[i - 1] + nums[i - 1]
        
        result = float('inf')
        for i in range(n):
            target = k * (i + 1)
            left = prefix_sum[i + 1] - prefix_sum[0]
            right = prefix_sum[n] - prefix_sum[i + 1]
            if target < left or target > right:
                continue
            left_idx = self.binary_search(prefix_sum, target, True)
            right_idx = self.binary_search(prefix_sum, target, False)
            if left_idx != -1 and right_idx != -1:
                result = min(result, i - left_idx + n - right_idx)
        
        return result if result != float('inf') else -1
    
    def binary_search(self, prefix_sum, target, is_left):
        left, right = 0, len(prefix_sum) - 1
        result = -1
        while left <= right:
            mid = left + (right - left) // 2
            if prefix_sum[mid] == target:
                return mid
            elif prefix_sum[mid] < target:
                result = mid
                left = mid + 1
            else:
                right = mid - 1
        return result