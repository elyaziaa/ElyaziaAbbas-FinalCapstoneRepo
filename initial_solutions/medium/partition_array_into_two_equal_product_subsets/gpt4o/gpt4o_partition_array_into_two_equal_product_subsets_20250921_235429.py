class Solution:
    def checkEqualPartitions(self, nums, target):
        from itertools import combinations
        n = len(nums)
        
        # Check all possible non-empty subsets
        for i in range(1, n):
            for subset in combinations(nums, i):
                product = 1
                for num in subset:
                    product *= num
                if product == target:
                    remaining = set(nums) - set(subset)
                    remaining_product = 1
                    for num in remaining:
                        remaining_product *= num
                    if remaining_product == target:
                        return True
        return False