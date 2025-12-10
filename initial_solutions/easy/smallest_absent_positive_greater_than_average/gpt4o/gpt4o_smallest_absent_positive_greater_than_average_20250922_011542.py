class Solution:
    def smallestAbsent(self, nums):
        average = sum(nums) / len(nums)
        nums_set = set(nums)
        candidate = int(average) + 1
        while candidate in nums_set:
            candidate += 1
        return candidate