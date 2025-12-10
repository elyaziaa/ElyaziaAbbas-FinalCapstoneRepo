class Solution:
    def solve(self, nums, k):
        n = len(nums)
        prefix_product = [1] * (n + 1)
        suffix_product = [1] * (n + 1)
        
        for i in range(n):
            prefix_product[i + 1] = (prefix_product[i] * nums[i]) % k
        
        for i in range(n - 1, -1, -1):
            suffix_product[i] = (suffix_product[i + 1] * nums[i]) % k
        
        result = [0] * k
        count = [0] * k
        
        for i in range(n + 1):
            count[suffix_product[i]] += 1
        
        for i in range(n):
            count[suffix_product[i]] -= 1
            for x in range(k):
                target = (x - prefix_product[i] + k) % k
                result[x] += count[target]
        
        return result
