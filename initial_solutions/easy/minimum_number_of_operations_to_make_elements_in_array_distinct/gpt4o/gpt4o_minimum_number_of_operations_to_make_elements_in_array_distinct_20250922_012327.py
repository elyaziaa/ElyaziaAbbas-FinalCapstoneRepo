class Solution:
    def minimumOperations(self, nums):
        seen = set()
        operations = 0
        i = 0
        while i < len(nums):
            if nums[i] in seen:
                operations += 1
                i += 3
            else:
                seen.add(nums[i])
                i += 1
        return operations