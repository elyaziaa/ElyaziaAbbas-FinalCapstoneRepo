class Solution:
    def minDeletion(self, s, k):
        from collections import Counter
        freq = Counter(s)
        if len(freq) <= k:
            return 0
        freq_values = sorted(freq.values(), reverse=True)
        deletions = 0
        while len(freq_values) > k:
            deletions += freq_values.pop()
        return deletions