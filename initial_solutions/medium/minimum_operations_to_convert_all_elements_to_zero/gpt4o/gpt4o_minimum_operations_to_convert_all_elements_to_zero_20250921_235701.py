class Solution:
    def minOperations(self, nums):
        operations = 0
        current_min = 0
        for num in sorted(set(nums)):
            if num > current_min:
                operations += 1
                current_min = num
        return operations