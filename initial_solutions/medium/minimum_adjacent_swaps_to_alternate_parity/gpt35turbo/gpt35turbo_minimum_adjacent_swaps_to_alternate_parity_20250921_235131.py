class Solution:
    def minSwaps(self, nums):
        odd = sum(1 for num in nums if num % 2 == 1)
        even = len(nums) - odd
        if abs(odd - even) > 1:
            return -1
        
        def count_swaps(start):
            return sum(1 for i, num in enumerate(nums[start:], start) if i % 2 != num % 2)
        
        if odd > even:
            return count_swaps(1)
        elif even > odd:
            return count_swaps(0)
        else:
            return min(count_swaps(0), count_swaps(1))