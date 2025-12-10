class Solution:
    def partitionString(self, s: str):
        segments = []
        seen_segments = set()
        current_segment = ""
        
        for i in range(len(s)):
            current_segment += s[i]
            if current_segment not in seen_segments:
                segments.append(current_segment)
                seen_segments.add(current_segment)
                current_segment = ""
        
        return segments