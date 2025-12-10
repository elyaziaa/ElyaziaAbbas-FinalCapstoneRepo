from itertools import permutations

class Solution:
    def solve(self, n, k):
        def is_alternating(perm):
            for i in range(len(perm) - 1):
                if (perm[i] % 2 == perm[i + 1] % 2):
                    return False
            return True

        nums = list(range(1, n + 1))
        alternating_perms = []
        
        for perm in permutations(nums):
            if is_alternating(perm):
                alternating_perms.append(perm)
                if len(alternating_perms) == k:
                    return list(alternating_perms[-1])
        
        return []
