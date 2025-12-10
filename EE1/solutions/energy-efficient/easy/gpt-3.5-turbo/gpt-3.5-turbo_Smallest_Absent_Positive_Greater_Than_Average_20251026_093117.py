class Solution:
    def solve(self, nums):
        total = sum(nums)
        n = len(nums)
        average = total / n
        
        smallest_absent = 1
        while smallest_absent in nums or smallest_absent <= average:
            smallest_absent += 1
        
        return smallest_absent