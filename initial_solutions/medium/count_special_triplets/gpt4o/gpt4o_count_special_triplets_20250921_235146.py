class Solution:
    def specialTriplets(self, nums):
        MOD = 10**9 + 7
        n = len(nums)
        count = 0
        for j in range(1, n - 1):
            count_i = 0
            count_k = 0
            for i in range(j):
                if nums[i] == nums[j] * 2:
                    count_i += 1
            for k in range(j + 1, n):
                if nums[k] == nums[j] * 2:
                    count_k += 1
            count = (count + count_i * count_k) % MOD
        return count