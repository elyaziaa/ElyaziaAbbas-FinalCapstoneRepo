class Solution:
    def minDeletion(self, s, k):
        freq = {}
        for char in s:
            if char in freq:
                freq[char] += 1
            else:
                freq[char] = 1
        
        distinct_chars = len(freq)
        if distinct_chars <= k:
            return 0
        else:
            sorted_freq = sorted(freq.values())
            deletions = 0
            for i in range(distinct_chars - k):
                deletions += sorted_freq[i]
            return deletions