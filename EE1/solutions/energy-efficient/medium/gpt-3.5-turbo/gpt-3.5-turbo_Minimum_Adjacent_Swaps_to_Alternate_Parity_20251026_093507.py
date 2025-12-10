class Solution:
    def solve(self, nums):
        even_count = sum(1 for num in nums if num % 2 == 0)
        odd_count = len(nums) - even_count
        
        if abs(even_count - odd_count) > 1:
            return -1
        
        def count_swaps(start):
            swaps = 0
            for i in range(start, len(nums), 2):
                if (i % 2 == 0 and nums[i] % 2 != 0) or (i % 2 != 0 and nums[i] % 2 == 0):
                    swaps += 1
            return swaps
        
        if even_count > odd_count:
            return count_swaps(0)
        elif even_count < odd_count:
            return count_swaps(1)
        else:
            return min(count_swaps(0), count_swaps(1))