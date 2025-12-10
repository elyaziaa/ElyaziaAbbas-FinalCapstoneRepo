class Solution:
    def maxGCDScore(self, nums, k: int):
        def gcd(a, b):
            while b:
                a, b = b, a % b
            return a
        
        n = len(nums)
        prefix_gcd = [0] * (n + 1)
        for i in range(1, n + 1):
            prefix_gcd[i] = gcd(prefix_gcd[i - 1], nums[i - 1])
        
        suffix_gcd = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            suffix_gcd[i] = gcd(suffix_gcd[i + 1], nums[i])
        
        result = 0
        for i in range(n):
            for j in range(i, n):
                current_gcd = gcd(prefix_gcd[i], suffix_gcd[j + 1])
                result = max(result, (j - i + 1) * current_gcd)
        
        return result