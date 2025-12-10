class Solution:
    def solve(self, nums, target):
        nums.sort()
        operations = 0
        
        for t in target:
            min_operations = float('inf')
            for num in nums:
                if num >= t:
                    min_operations = min(min_operations, num - t)
                else:
                    multiple = (t + num - 1) // num
                    min_operations = min(min_operations, multiple * num - t)
            operations += min_operations
        
        return operations
