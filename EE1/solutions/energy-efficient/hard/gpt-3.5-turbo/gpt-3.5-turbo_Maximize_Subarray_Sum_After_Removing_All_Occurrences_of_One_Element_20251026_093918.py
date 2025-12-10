class Solution:
    def solve(self, nums):
        max_sum = float('-inf')
        current_sum = 0
        max_single = float('-inf')
        current_single = 0
        
        for num in nums:
            current_sum = max(current_sum + num, num)
            max_sum = max(max_sum, current_sum)
            
            current_single = max(current_single + num, num)
            max_single = max(max_single, current_single)
        
        if max_single == max_sum:
            return max_sum
        
        return max(max_sum, max_sum - max_single)