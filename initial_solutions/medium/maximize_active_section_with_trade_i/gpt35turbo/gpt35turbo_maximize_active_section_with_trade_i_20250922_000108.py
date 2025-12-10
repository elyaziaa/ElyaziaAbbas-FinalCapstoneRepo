class Solution:
    def maxActiveSectionsAfterTrade(self, s: str):
        s = '1' + s + '1'
        max_sections = s.count('1')
        
        for i in range(1, len(s)-1):
            if s[i] == '0':
                left = i
                right = i
                while s[left-1] == '1':
                    left -= 1
                while s[right+1] == '1':
                    right += 1
                max_sections = max(max_sections, right - left + 1)
        
        return max_sections