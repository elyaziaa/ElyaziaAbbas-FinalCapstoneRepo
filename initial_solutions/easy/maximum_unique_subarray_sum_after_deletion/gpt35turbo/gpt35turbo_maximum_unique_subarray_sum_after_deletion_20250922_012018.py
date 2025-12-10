class Solution:
    def maxSum(self, nums):
        max_sum = 0
        unique_nums = set()
        
        for num in nums:
            if num not in unique_nums:
                unique_nums.add(num)
                max_sum += num
        
        return max_sum