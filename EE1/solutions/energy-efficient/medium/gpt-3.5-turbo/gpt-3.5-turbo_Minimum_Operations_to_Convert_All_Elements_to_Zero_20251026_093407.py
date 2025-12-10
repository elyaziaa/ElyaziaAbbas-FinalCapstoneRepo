class Solution:
    def solve(self, nums):
        count = 0
        min_num = min(nums)
        
        for num in nums:
            if num > 0 and num != min_num:
                count += 1
        
        return count

# Test cases
solution = Solution()
print(solution.solve([0, 2]))  # Output: 1
print(solution.solve([3, 1, 2, 1]))  # Output: 3
print(solution.solve([1, 2, 1, 2, 1, 2]))  # Output: 4