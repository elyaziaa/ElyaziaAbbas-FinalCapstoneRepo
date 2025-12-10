class Solution:
    def solve(self, s):
        segments = []
        seen = set()
        current_segment = ""
        
        for char in s:
            current_segment += char
            if current_segment in seen:
                current_segment = char
            seen.add(current_segment)
            if current_segment not in segments:
                segments.append(current_segment)
        
        return segments
