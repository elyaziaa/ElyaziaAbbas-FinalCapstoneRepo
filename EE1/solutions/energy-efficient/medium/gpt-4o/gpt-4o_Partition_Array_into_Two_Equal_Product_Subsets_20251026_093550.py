from itertools import combinations
from math import prod

class Solution:
    def solve(self, nums, target):
        n = len(nums)
        
        # Check all possible non-empty subsets
        for i in range(1, n):
            for subset in combinations(nums, i):
                if prod(subset) == target:
                    remaining = [x for x in nums if x not in subset]
                    if remaining and prod(remaining) == target:
                        return True
        return False
