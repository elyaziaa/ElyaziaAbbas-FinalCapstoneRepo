class Solution:
    def partitionString(self, s):
        seen_segments = set()
        segments = []
        current_segment = ""
        
        for char in s:
            current_segment += char
            if current_segment in seen_segments:
                segments.append(current_segment[:-1])
                seen_segments.add(current_segment[:-1])
                current_segment = char
        segments.append(current_segment)
        
        return segments