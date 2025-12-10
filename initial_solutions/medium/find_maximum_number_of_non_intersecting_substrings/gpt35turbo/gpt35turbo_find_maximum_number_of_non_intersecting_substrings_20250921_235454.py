class Solution:
    def maxSubstrings(self, word: str):
        def is_valid_substring(s):
            return len(s) >= 4 and s[0] == s[-1] and len(set(s)) == 1
        
        result = []
        start = 0
        end = len(word)
        
        while start < end:
            for i in range(end-1, start, -1):
                if word[i] == word[start]:
                    substring = word[start:i+1]
                    if is_valid_substring(substring):
                        result.append(substring)
                        start = i + 1
                        break
            start += 1
        
        return len(result)