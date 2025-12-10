class Solution:
    def concatenatedDivisibility(self, nums, k):
        from itertools import permutations
        
        def is_divisible_by_k(perm):
            concatenated_number = int(''.join(map(str, perm)))
            return concatenated_number % k == 0
        
        nums.sort()
        for perm in permutations(nums):
            if is_divisible_by_k(perm):
                return list(perm)
        
        return []