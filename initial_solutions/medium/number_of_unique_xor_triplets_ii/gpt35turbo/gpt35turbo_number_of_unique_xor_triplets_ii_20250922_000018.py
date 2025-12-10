class Solution:
    def uniqueXorTriplets(self, nums):
        count = 0
        n = len(nums)
        for i in range(n):
            for j in range(i, n):
                for k in range(j, n):
                    xor = nums[i] ^ nums[j] ^ nums[k]
                    count += 1
        return len(set(xor for i in range(n) for j in range(i, n) for k in range(j, n) if i <= j <= k))