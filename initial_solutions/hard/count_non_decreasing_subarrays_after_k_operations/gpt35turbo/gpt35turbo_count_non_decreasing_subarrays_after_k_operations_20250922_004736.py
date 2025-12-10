class Solution:
    def countNonDecreasingSubarrays(self, nums, k: int):
        n = len(nums)
        result = 0
        
        for i in range(n):
            j = i
            while j < n and (j == i or nums[j] >= nums[j - 1]):
                j += 1
            length = j - i
            result += (length * (length + 1)) // 2
            
            if k == 0:
                continue
            
            j -= 1
            while j < n and k >= nums[j] - nums[j - 1]:
                k -= nums[j] - nums[j - 1]
                result += length
                j += 1
        
        return result