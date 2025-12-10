class Solution:
    def partitionArray(self, nums, k):
        from collections import Counter
        count = Counter(nums)
        if len(nums) % k != 0:
            return False
        for freq in count.values():
            if freq > len(nums) // k:
                return False
        return True