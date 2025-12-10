class Solution:
    def maxNumOfSubstrings(self, word: str) -> int:
        first_occurrence = {c: i for i, c in reversed(list(enumerate(word)))}
        last_occurrence = {c: i for i, c in enumerate(word)}
        
        intervals = []
        for c in set(word):
            start = first_occurrence[c]
            end = last_occurrence[c]
            i = start
            while i <= end:
                start = min(start, first_occurrence[word[i]])
                end = max(end, last_occurrence[word[i]])
                i += 1
            intervals.append((start, end))
        
        intervals.sort(key=lambda x: x[1])
        
        res = []
        prev_end = -1
        for start, end in intervals:
            if start > prev_end:
                res.append((start, end))
                prev_end = end
        
        return len(res)