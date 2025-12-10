class Solution:
    def splitArray(self, nums):
        sum_A = sum([nums[i] for i in range(len(nums)) if i > 1 and all(i % j != 0 for j in range(2, int(i**0.5)+1)])
        sum_B = sum([nums[i] for i in range(len(nums)) if i <= 1 or any(i % j == 0 for j in range(2, int(i**0.5)+1)])
        
        return abs(sum_A - sum_B)