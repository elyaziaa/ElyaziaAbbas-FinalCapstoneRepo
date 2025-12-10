class Solution:
    def perfectPairs(self, nums):
        count = 0
        n = len(nums)
        for i in range(n):
            for j in range(i + 1, n):
                a, b = nums[i], nums[j]
                min_diff = min(abs(a - b), abs(a + b))
                min_val = min(abs(a), abs(b))
                max_diff = max(abs(a - b), abs(a + b))
                max_val = max(abs(a), abs(b))
                if min_diff <= min_val and max_diff >= max_val:
                    count += 1
        return count