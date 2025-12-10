
class Solution:
    def solve(self, n, conflictingPairs):
        def count_non_conflicting_subarrays(pairs):
            non_conflicting = [True] * (n + 1)
            for a, b in pairs:
                non_conflicting[a] = False
                non_conflicting[b] = False
            
            total_subarrays = 0
            current_length = 0
            for i in range(1, n + 1):
                if non_conflicting[i]:
                    current_length += 1
                else:
                    total_subarrays += (current_length * (current_length + 1)) // 2
                    current_length = 0
            total_subarrays += (current_length * (current_length + 1)) // 2
            return total_subarrays

        max_subarrays = 0
        for i in range(len(conflictingPairs)):
            remaining_pairs = conflictingPairs[:i] + conflictingPairs[i+1:]
            max_subarrays = max(max_subarrays, count_non_conflicting_subarrays(remaining_pairs))
        
        return max_subarrays
