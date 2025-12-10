class Solution:
    def solve(self, nums, k):
        from collections import Counter
        freq = Counter(nums)
        if len(nums) % k != 0:
            return False
        max_freq = max(freq.values())
        if max_freq > len(nums) // k:
            return False
        return True
