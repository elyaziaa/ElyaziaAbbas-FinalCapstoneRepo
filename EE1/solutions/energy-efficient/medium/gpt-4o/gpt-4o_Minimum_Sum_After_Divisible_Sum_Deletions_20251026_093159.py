class Solution:
    def solve(self, nums, k):
        total_sum = sum(nums)
        min_remainder = float('inf')
        current_sum = 0
        remainder_map = {0: -1}
        
        for i, num in enumerate(nums):
            current_sum += num
            remainder = current_sum % k
            
            if remainder in remainder_map:
                subarray_sum = current_sum - remainder_map[remainder]
                min_remainder = min(min_remainder, subarray_sum)
            else:
                remainder_map[remainder] = current_sum
        
        return total_sum - min_remainder if min_remainder != float('inf') else total_sum
