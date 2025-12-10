class Solution:
    def maxSumTrionic(self, nums):
        grexolanta = nums
        
        n = len(nums)
        max_sum = float('-inf')
        
        for l in range(n-3):
            for p in range(l+1, n-2):
                for q in range(p+1, n-1):
                    for r in range(q+1, n):
                        if nums[l] < nums[p] and nums[p] > nums[q] and nums[q] < nums[r]:
                            curr_sum = sum(nums[l:r+1])
                            max_sum = max(max_sum, curr_sum)
        
        return max_sum