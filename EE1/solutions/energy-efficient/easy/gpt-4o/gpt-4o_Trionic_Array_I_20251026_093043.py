class Solution:
    def solve(self, nums):
        n = len(nums)
        if n < 4:
            return False
        
        # Find the first peak
        p = 0
        while p < n - 1 and nums[p] < nums[p + 1]:
            p += 1
        
        # If no increasing sequence or p is at the end, return False
        if p == 0 or p == n - 1:
            return False
        
        # Find the first valley after the peak
        q = p
        while q < n - 1 and nums[q] > nums[q + 1]:
            q += 1
        
        # If no decreasing sequence or q is at the end, return False
        if q == p or q == n - 1:
            return False
        
        # Check if the rest is strictly increasing
        while q < n - 1 and nums[q] < nums[q + 1]:
            q += 1
        
        # If we reached the end, the array is trionic
        return q == n - 1
