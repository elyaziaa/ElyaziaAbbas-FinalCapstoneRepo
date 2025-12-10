class Solution:
    def isTrionic(self, nums):
        n = len(nums)
        if n < 3:
            return False
        
        # Find the peak of the first increasing sequence
        p = 0
        while p < n - 1 and nums[p] < nums[p + 1]:
            p += 1
        
        # If no increasing sequence is found or it reaches the end
        if p == 0 or p == n - 1:
            return False
        
        # Find the end of the decreasing sequence
        q = p
        while q < n - 1 and nums[q] > nums[q + 1]:
            q += 1
        
        # If no decreasing sequence is found or it reaches the end
        if q == p or q == n - 1:
            return False
        
        # Check if the remaining part is strictly increasing
        for i in range(q, n - 1):
            if nums[i] >= nums[i + 1]:
                return False
        
        return True