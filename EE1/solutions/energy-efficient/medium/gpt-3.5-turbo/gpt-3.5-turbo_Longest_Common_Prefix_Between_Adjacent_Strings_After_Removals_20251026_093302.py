class Solution:
    def solve(self, words):
        def longest_common_prefix(s1, s2):
            i = 0
            while i < len(s1) and i < len(s2) and s1[i] == s2[i]:
                i += 1
            return i
        
        n = len(words)
        result = []
        
        for i in range(n):
            new_words = words[:i] + words[i+1:]
            max_prefix = 0
            for j in range(len(new_words) - 1):
                max_prefix = max(max_prefix, longest_common_prefix(new_words[j], new_words[j+1]))
            result.append(max_prefix)
        
        return result