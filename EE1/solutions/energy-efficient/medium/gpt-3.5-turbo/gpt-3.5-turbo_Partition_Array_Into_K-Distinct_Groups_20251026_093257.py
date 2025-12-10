class Solution:
    def canPartition(self, nums, k):
        if len(nums) % k != 0:
            return False
        
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1
        
        for key in count:
            if count[key] > k:
                return False
        
        return True