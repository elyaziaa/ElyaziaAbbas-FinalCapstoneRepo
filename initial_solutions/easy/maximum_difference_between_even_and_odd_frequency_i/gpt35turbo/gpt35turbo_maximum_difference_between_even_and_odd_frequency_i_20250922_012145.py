class Solution:
    def maxDifference(self, s: str):
        freq = {}
        for char in s:
            if char in freq:
                freq[char] += 1
            else:
                freq[char] = 1
        
        odd_freq = []
        even_freq = []
        for key, value in freq.items():
            if value % 2 == 0:
                even_freq.append(value)
            else:
                odd_freq.append(value)
        
        return max(odd_freq) - max(even_freq)