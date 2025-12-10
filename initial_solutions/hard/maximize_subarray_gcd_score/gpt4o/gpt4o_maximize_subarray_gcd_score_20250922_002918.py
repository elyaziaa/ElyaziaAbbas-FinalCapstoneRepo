class Solution:
    def maxGCDScore(self, nums, k):
        from math import gcd
        from collections import defaultdict

        def calculate_gcd(arr):
            result = arr[0]
            for num in arr[1:]:
                result = gcd(result, num)
            return result

        n = len(nums)
        max_score = 0

        for i in range(n):
            current_gcd = nums[i]
            for j in range(i, n):
                current_gcd = gcd(current_gcd, nums[j])
                length = j - i + 1
                score = length * current_gcd
                max_score = max(max_score, score)

        nums.sort(reverse=True)
        for i in range(min(k, n)):
            nums[i] *= 2

        for i in range(n):
            current_gcd = nums[i]
            for j in range(i, n):
                current_gcd = gcd(current_gcd, nums[j])
                length = j - i + 1
                score = length * current_gcd
                max_score = max(max_score, score)

        return max_score