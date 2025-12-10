class Solution:
    def solve(self, nums, k):
        prefix_sum = [0]
        for num in nums:
            prefix_sum.append((prefix_sum[-1] + num) % k)
        
        remainders = {}
        result = 0
        for ps in prefix_sum:
            if ps in remainders:
                result = max(result, sum(nums[remainders[ps]+1:remainders[ps]+1+(len(nums)-remainders[ps]-1)//k*k]))
            remainders[ps] = len(nums)
            len(nums) -= 1
        
        return sum(nums) - result