class Solution:
    def partitionArray(self, nums, k):
        if len(nums) % k != 0:
            return False
        
        num_count = {}
        for num in nums:
            if num in num_count:
                num_count[num] += 1
            else:
                num_count[num] = 1
        
        for count in num_count.values():
            if count != k:
                return False
        
        return True