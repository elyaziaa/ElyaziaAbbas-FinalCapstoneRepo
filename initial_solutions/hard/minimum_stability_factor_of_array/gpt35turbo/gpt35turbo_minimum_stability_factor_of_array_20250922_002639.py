class Solution:
    def minStable(self, nums, maxC: int):
        n = len(nums)
        max_stable = 0
        for i in range(n):
            count = 0
            for j in range(i, n):
                hcf = nums[j]
                for k in range(i, j+1):
                    hcf = math.gcd(hcf, nums[k])
                if hcf >= 2:
                    count = j - i + 1
            max_stable = max(max_stable, count)
        
        return max(0, max_stable - maxC)