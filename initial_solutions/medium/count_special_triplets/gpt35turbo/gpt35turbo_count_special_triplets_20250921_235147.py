class Solution:
    def specialTriplets(self, nums):
        count = 0
        n = len(nums)
        
        for i in range(n):
            for j in range(i+1, n):
                if nums[j] == nums[i] * 2:
                    for k in range(j+1, n):
                        if nums[k] == nums[j] * 2:
                            count += 1
        
        return count % (10**9 + 7)