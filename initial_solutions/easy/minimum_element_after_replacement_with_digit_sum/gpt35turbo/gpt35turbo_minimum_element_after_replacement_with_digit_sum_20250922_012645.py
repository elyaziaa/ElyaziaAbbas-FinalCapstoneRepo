class Solution:
    def minElement(self, nums):
        def digit_sum(num):
            return sum(int(digit) for digit in str(num))
        
        updated_nums = [digit_sum(num) for num in nums]
        return min(updated_nums)