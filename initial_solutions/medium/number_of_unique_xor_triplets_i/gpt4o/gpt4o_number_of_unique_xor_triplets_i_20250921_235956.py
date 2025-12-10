class Solution:
    def uniqueXorTriplets(self, nums):
        n = len(nums)
        prefix_xor = [0] * (n + 1)
        for i in range(n):
            prefix_xor[i + 1] = prefix_xor[i] ^ nums[i]
        
        unique_xor_values = set()
        for i in range(n):
            for j in range(i, n):
                for k in range(j, n):
                    xor_value = prefix_xor[i] ^ prefix_xor[j + 1] ^ prefix_xor[k + 1]
                    unique_xor_values.add(xor_value)
        
        return len(unique_xor_values)