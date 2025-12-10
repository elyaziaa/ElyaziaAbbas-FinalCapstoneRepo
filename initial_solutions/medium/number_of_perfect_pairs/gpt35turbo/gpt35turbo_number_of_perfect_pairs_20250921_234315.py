class Solution:
    def perfectPairs(self, nums):
        count = 0
        for i in range(len(nums)):
            for j in range(i+1, len(nums)):
                a = nums[i]
                b = nums[j]
                min_diff = min(abs(a - b), abs(a + b))
                max_diff = max(abs(a - b), abs(a + b))
                if min_diff <= min(abs(a), abs(b)) and max_diff >= max(abs(a), abs(b)):
                    count += 1
        return count