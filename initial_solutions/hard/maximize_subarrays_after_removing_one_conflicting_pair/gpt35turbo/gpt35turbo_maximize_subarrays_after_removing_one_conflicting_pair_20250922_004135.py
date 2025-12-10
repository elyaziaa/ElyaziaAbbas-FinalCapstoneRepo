class Solution:
    def maxSubarrays(self, n, conflictingPairs):
        pairs = set(map(tuple, conflictingPairs))
        max_subarrays = n * (n + 1) // 2
        for a, b in conflictingPairs:
            if (a - 1, b - 1) in pairs or (b - 1, a - 1) in pairs:
                continue
            start = a - 1
            end = b - 1
            count = (start + 1) * (n - end) + (end - start)
            max_subarrays -= count
        return max_subarrays