class Solution:
    def minDeletions(self, s: str, k: int) -> int:
        freq = {}
        for char in s:
            freq[char] = freq.get(char, 0) + 1
        
        distinct_chars = len(freq)
        if distinct_chars <= k:
            return 0
        
        sorted_freq = sorted(freq.values(), reverse=True)
        deletions = 0
        for i in range(distinct_chars - k):
            deletions += sorted_freq[i]
        
        return deletions