class Solution:
    def canMakeEqual(self, nums, k: int):
        total_negatives = sum(1 for num in nums if num == -1)
        remaining_operations = k - total_negatives
        return remaining_operations >= 0 and remaining_operations % 2 == 0