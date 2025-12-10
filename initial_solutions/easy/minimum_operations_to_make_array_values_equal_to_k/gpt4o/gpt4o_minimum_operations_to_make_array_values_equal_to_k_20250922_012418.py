class Solution:
    def minOperations(self, nums, k):
        if any(num < k for num in nums):
            return -1
        
        nums.sort(reverse=True)
        operations = 0
        current_max = nums[0]
        
        for num in nums:
            if num > k:
                if num < current_max:
                    operations += 1
                    current_max = num
            else:
                break
        
        return operations + 1 if current_max > k else operations