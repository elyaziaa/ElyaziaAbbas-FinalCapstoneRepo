class Solution:
    def permute(self, n, k):
        from itertools import permutations
        
        def is_alternating(perm):
            for i in range(len(perm) - 1):
                if (perm[i] % 2 == perm[i + 1] % 2):
                    return False
            return True
        
        all_perms = permutations(range(1, n + 1))
        alternating_perms = filter(is_alternating, all_perms)
        
        for i, perm in enumerate(alternating_perms, start=1):
            if i == k:
                return list(perm)
        
        return []