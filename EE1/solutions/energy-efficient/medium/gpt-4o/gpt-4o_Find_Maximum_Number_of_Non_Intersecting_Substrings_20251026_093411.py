class Solution:
    def solve(self, word):
        n = len(word)
        first = {}
        last = {}
        
        # Record the first and last occurrence of each character
        for i, c in enumerate(word):
            if c not in first:
                first[c] = i
            last[c] = i
        
        # Collect valid substrings
        substrings = []
        for c in set(word):
            start = first[c]
            end = last[c]
            # Extend the end to include all characters between start and end
            i = start
            while i <= end:
                end = max(end, last[word[i]])
                i += 1
            if end - start + 1 >= 4:
                substrings.append((start, end))
        
        # Sort substrings by their end index
        substrings.sort(key=lambda x: x[1])
        
        # Select non-overlapping substrings
        count = 0
        prev_end = -1
        for start, end in substrings:
            if start > prev_end:
                count += 1
                prev_end = end
        
        return count
