class Solution:
    def smallestAbsent(self, nums):
        avg = sum(nums) / len(nums)
        smallest_absent = 1
        
        while smallest_absent <= avg:
            if smallest_absent not in nums:
                return smallest_absent
            smallest_absent += 1
        
        return smallest_absent