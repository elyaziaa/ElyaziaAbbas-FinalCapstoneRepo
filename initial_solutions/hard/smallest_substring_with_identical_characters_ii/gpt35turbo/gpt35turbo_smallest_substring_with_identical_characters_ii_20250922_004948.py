class Solution:
    def minLength(self, s, numOps):
        n = len(s)
        left = 0
        right = 0
        count = 0
        max_freq = 0
        freq = {}
        result = float('inf')
        
        while right < n:
            if s[right] not in freq:
                freq[s[right]] = 0
            freq[s[right]] += 1
            max_freq = max(max_freq, freq[s[right]])
            count += 1
            
            while count - max_freq > numOps:
                freq[s[left]] -= 1
                count -= 1
                left += 1
            
            result = min(result, right - left + 1)
            right += 1
        
        return result