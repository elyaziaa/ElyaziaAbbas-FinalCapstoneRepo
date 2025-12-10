class Solution:
    def concatenatedDivisibility(self, nums, k: int):
        from itertools import permutations
        
        for perm in permutations(nums):
            num_str = ''.join(str(num) for num in perm)
            if int(num_str) % k == 0:
                return list(perm)
        
        return []