class Solution:
    def solve(self, nums, k):
        n = len(nums)
        prefix_prod = [1] * (n + 1)
        suffix_prod = [1] * (n + 1)
        for i in range(n):
            prefix_prod[i + 1] = prefix_prod[i] * nums[i] % k
        for i in range(n - 1, -1, -1):
            suffix_prod[i] = suffix_prod[i + 1] * nums[i] % k
        
        result = [0] * k
        for i in range(n):
            result[prefix_prod[i] * suffix_prod[i + 1] % k] += 1
        
        return result