class Solution:
    def uniqueXorTriplets(self, nums):
        xor_values = set()
        n = len(nums)
        
        for i in range(n):
            for j in range(i, n):
                for k in range(j, n):
                    xor_values.add(nums[i] ^ nums[j] ^ nums[k])
        
        return len(xor_values)