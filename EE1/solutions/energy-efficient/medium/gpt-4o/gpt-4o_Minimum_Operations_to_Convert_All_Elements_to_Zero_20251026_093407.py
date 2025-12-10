class Solution:
    def solve(self, nums):
        operations = 0
        last_min = -1
        for num in sorted(set(nums)):
            if num > last_min:
                operations += 1
                last_min = num
        return operations
