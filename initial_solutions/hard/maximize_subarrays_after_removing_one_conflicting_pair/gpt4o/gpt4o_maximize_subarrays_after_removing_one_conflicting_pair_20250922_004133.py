class Solution:
    def maxSubarrays(self, n, conflictingPairs):
        def count_subarrays(remaining_pairs):
            nonlocal n
            conflict_set = set()
            for a, b in remaining_pairs:
                conflict_set.add((min(a, b), max(a, b)))
            
            total_subarrays = n * (n + 1) // 2
            for a, b in remaining_pairs:
                if a > b:
                    a, b = b, a
                left = a - 1
                right = n - b
                total_subarrays -= (left + 1) * (right + 1)
            return total_subarrays
        
        max_subarrays = 0
        for i in range(len(conflictingPairs)):
            remaining_pairs = conflictingPairs[:i] + conflictingPairs[i+1:]
            max_subarrays = max(max_subarrays, count_subarrays(remaining_pairs))
        
        return max_subarrays