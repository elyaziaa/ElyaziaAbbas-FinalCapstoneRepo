class Solution:
    def solve(self, nums, queries):
        result = 0
        for l, r, k, v in queries:
            idx = l
            while idx <= r:
                nums[idx] = (nums[idx] * v) % (10**9 + 7)
                idx += k
        
        for num in nums:
            result ^= num
        
        return result