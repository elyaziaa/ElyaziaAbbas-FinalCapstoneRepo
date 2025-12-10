class Solution:
    def longestCommonPrefix(self, words, k):
        def common_prefix(word1, word2):
            i = 0
            while i < len(word1) and i < len(word2) and word1[i] == word2[i]:
                i += 1
            return i
        
        n = len(words)
        answer = []
        
        for i in range(n):
            prefixes = []
            for j in range(n):
                if i != j:
                    prefixes.append(common_prefix(words[i], words[j]))
            prefixes.sort(reverse=True)
            answer.append(sum(prefixes[:k]))
        
        return answer