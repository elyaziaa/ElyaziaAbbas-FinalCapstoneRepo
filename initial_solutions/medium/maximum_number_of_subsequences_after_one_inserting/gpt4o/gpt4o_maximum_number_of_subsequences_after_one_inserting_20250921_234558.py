class Solution:
    def numOfSubsequences(self, s):
        count_L = 0
        count_LC = 0
        count_LCT = 0
        for char in s:
            if char == 'L':
                count_L += 1
            elif char == 'C':
                count_LC += count_L
            elif char == 'T':
                count_LCT += count_LC
        
        max_subsequences = count_LCT
        current_L = 0
        current_LC = 0
        
        for char in s:
            if char == 'L':
                current_L += 1
            elif char == 'C':
                current_LC += current_L
            elif char == 'T':
                max_subsequences = max(max_subsequences, count_LC + current_LC)
        
        max_subsequences = max(max_subsequences, count_LC)
        
        return max_subsequences