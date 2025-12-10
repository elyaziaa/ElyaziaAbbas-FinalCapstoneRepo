class Solution:
    def longestCommonPrefix(self, words):
        def common_prefix(s1, s2):
            i = 0
            while i < len(s1) and i < len(s2) and s1[i] == s2[i]:
                i += 1
            return i
        
        result = []
        for i in range(len(words)):
            temp = words[:i] + words[i+1:]
            max_prefix = 0
            for j in range(len(temp) - 1):
                max_prefix = max(max_prefix, common_prefix(temp[j], temp[j+1]))
            result.append(max_prefix)
        
        return result