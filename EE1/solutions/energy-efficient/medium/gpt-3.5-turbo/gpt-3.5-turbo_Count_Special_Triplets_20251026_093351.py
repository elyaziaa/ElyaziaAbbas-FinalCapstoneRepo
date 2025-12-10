class Solution:
    def solve(self, nums):
        count = 0
        num_count = {}
        
        for k in range(len(nums)):
            if nums[k] in num_count:
                count += num_count[nums[k]]
            
            for j in range(k):
                if nums[k] == nums[j] * 2:
                    if nums[j] in num_count:
                        num_count[nums[j]] += 1
                    else:
                        num_count[nums[j]] = 1
        
        return count % (10**9 + 7)