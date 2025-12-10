class Solution:
    def minimumOperations(self, nums):
        total = sum(nums)
        target = total // 3
        count = 0
        
        for num in nums:
            diff = num % 3
            if diff == 1:
                if num > 1 and (total - num) % 3 == 2:
                    count += 2
                else:
                    count += 1
            elif diff == 2:
                if num < target and (total - num) % 3 == 1:
                    count += 2
                else:
                    count += 1
        
        return count