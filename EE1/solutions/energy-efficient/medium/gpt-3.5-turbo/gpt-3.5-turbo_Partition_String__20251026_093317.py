class Solution:
    def partitionString(self, s):
        seen = set()
        segments = []
        start = 0
        
        for i in range(len(s)):
            if s[i] in seen:
                segments.append(s[start:i])
                seen = set()
                start = i
            seen.add(s[i])
        
        segments.append(s[start:])
        
        return segments