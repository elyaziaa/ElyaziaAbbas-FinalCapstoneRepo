class Solution:
    def solve(self, n, conflictingPairs):
        def count_subarrays(arr, a, b):
            res = 0
            count = 0
            for num in arr:
                if num != a and num != b:
                    count += 1
                    res += count
                else:
                    count = 0
            return res
        
        max_subarrays = 0
        for i in range(len(conflictingPairs)):
            a, b = conflictingPairs[i]
            subarrays_count = count_subarrays(list(range(1, n+1)), a, b)
            max_subarrays = max(max_subarrays, subarrays_count)
        
        return max_subarrays