class Solution:
    def solve(self, nums, k, limit):
        max_product = -1
        
        def backtrack(curr_product, curr_sum, start, is_even):
            nonlocal max_product
            
            if curr_sum == k:
                max_product = max(max_product, curr_product)
            
            for i in range(start, len(nums)):
                if is_even:
                    backtrack(curr_product * nums[i], curr_sum + nums[i], i + 1, not is_even)
                else:
                    backtrack(curr_product * nums[i], curr_sum - nums[i], i + 1, not is_even)
        
        backtrack(1, 0, 0, True)
        
        return max_product if max_product <= limit else -1