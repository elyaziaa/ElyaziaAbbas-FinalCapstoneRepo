class Solution:
    def largestInteger(self, nums, k):
        from collections import defaultdict
        
        count = defaultdict(int)
        
        for i in range(len(nums) - k + 1):
            subarray = nums[i:i+k]
            unique_elements = set(subarray)
            for num in unique_elements:
                count[num] += 1
        
        largest_almost_missing = -1
        for num in count:
            if count[num] == 1:
                largest_almost_missing = max(largest_almost_missing, num)
        
        return largest_almost_missing