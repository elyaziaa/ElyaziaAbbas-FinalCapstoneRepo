class Solution:
    def solve(self, nums):
        count = 0
        total_sum = sum(nums)
        left_sum = 0
        
        for num in nums[:-1]:
            left_sum += num
            if (total_sum - left_sum) % 2 == 0:
                count += 1
        
        return count