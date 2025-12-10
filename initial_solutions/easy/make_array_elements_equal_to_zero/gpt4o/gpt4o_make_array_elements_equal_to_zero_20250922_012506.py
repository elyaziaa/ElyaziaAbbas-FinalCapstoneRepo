class Solution:
    def countValidSelections(self, nums):
        def canMakeZero(start, direction):
            n = len(nums)
            nums_copy = nums[:]
            curr = start
            while 0 <= curr < n:
                if nums_copy[curr] == 0:
                    curr += direction
                else:
                    nums_copy[curr] -= 1
                    direction *= -1
                    curr += direction
            return all(x == 0 for x in nums_copy)

        count = 0
        for i in range(len(nums)):
            if nums[i] == 0:
                if canMakeZero(i, 1) or canMakeZero(i, -1):
                    count += 1
        return count