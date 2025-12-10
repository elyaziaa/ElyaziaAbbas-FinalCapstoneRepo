class Solution:
    def minDeletion(self, s, k):
        freq = {}
        for char in s:
            if char in freq:
                freq[char] += 1
            else:
                freq[char] = 1
        if len(freq) <= k:
            return 0
        freq_values = sorted(freq.values())
        deletions = 0
        while len(freq_values) > k:
            deletions += freq_values.pop(0)
        return deletions