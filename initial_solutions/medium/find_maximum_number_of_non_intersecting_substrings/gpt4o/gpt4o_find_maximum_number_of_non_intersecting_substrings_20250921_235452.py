class Solution:
    def maxSubstrings(self, word: str):
        n = len(word)
        last_occurrence = {}
        for i, c in enumerate(word):
            last_occurrence[c] = i
        
        substrings = []
        i = 0
        while i < n:
            start = i
            end = last_occurrence[word[i]]
            if end - start + 1 >= 4:
                j = start
                while j <= end:
                    end = max(end, last_occurrence[word[j]])
                    j += 1
                substrings.append((start, end))
                i = end + 1
            else:
                i += 1
        
        substrings.sort(key=lambda x: x[1] - x[0], reverse=True)
        
        result = []
        last_end = -1
        for start, end in substrings:
            if start > last_end:
                result.append((start, end))
                last_end = end
        
        return len(result)