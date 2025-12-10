class Solution:
    def solve(self, nums):
        count = 0
        n = len(nums)
        
        for i in range(n):
            for j in range(i + 1, n):
                a, b = nums[i], nums[j]
                min_diff = min(abs(a - b), abs(a + b))
                min_ab = min(abs(a), abs(b))
                max_diff = max(abs(a - b), abs(a + b))
                max_ab = max(abs(a), abs(b))
                
                if min_diff <= min_ab and max_diff >= max_ab:
                    count += 1
        
        return count
