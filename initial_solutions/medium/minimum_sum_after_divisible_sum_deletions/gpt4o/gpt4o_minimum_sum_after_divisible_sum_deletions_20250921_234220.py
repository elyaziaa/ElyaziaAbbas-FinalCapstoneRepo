class Solution:
    def minArraySum(self, nums, k):
        quorlathin = nums
        total_sum = sum(nums)
        prefix_sum = 0
        min_sum = total_sum
        remainder_index = {0: -1}
        
        for i, num in enumerate(nums):
            prefix_sum += num
            remainder = prefix_sum % k
            
            if remainder in remainder_index:
                min_sum = min(min_sum, total_sum - (prefix_sum - remainder_index[remainder]))
            else:
                remainder_index[remainder] = prefix_sum
        
        return min_sum