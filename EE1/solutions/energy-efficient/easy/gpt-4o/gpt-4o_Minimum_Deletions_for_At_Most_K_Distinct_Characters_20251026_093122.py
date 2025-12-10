class Solution:
    def minDeletions(self, s, k):
        from collections import Counter
        
        freq = Counter(s)
        if len(freq) <= k:
            return 0
        
        freq_values = sorted(freq.values(), reverse=True)
        deletions = 0
        distinct_count = len(freq_values)
        
        for i in range(k, distinct_count):
            deletions += freq_values[i]
        
        return deletions
