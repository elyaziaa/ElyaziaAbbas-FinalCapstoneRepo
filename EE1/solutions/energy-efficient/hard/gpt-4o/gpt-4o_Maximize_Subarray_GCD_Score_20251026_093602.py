from math import gcd

class Solution:
    def solve(self, nums, k):
        def calculate_gcd(arr):
            result = arr[0]
            for num in arr[1:]:
                result = gcd(result, num)
            return result
        
        def max_gcd_score(nums):
            max_score = 0
            n = len(nums)
            for i in range(n):
                current_gcd = nums[i]
                for j in range(i, n):
                    current_gcd = gcd(current_gcd, nums[j])
                    score = (j - i + 1) * current_gcd
                    max_score = max(max_score, score)
            return max_score
        
        n = len(nums)
        max_score = max_gcd_score(nums)
        
        for i in range(n):
            original = nums[i]
            nums[i] *= 2
            max_score = max(max_score, max_gcd_score(nums))
            nums[i] = original
        
        return max_score
