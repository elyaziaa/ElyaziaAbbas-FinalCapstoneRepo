class Solution:
    def isTrionic(self, nums):
        n = len(nums)
        if n < 3:
            return False
        
        # Find the longest increasing prefix
        p = 0
        while p + 1 < n and nums[p] < nums[p + 1]:
            p += 1
        
        # If no increasing part or p is at the end, return False
        if p == 0 or p == n - 1:
            return False
        
        # Find the longest decreasing middle
        q = p
        while q + 1 < n and nums[q] > nums[q + 1]:
            q += 1
        
        # If no decreasing part or q is at the end, return False
        if q == p or q == n - 1:
            return False
        
        # Check if the remaining part is strictly increasing
        for i in range(q, n - 1):
            if nums[i] >= nums[i + 1]:
                return False
        
        return True