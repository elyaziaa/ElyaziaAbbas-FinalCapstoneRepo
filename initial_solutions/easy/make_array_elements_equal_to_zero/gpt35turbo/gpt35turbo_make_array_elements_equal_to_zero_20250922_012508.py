class Solution:
    def countValidSelections(self, nums):
        count = 0
        n = len(nums)
        
        for i in range(n):
            if nums[i] == 0:
                left, right = i, i
                while left >= 0 and right < n:
                    if nums[left] == 0:
                        count += 1
                        left -= 1
                    elif nums[right] == 0:
                        count += 1
                        right += 1
                    else:
                        break
        
        return count