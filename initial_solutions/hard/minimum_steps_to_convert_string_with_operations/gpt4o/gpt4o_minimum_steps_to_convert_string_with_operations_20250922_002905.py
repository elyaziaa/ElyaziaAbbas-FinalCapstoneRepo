class Solution:
    def minOperations(self, word1, word2):
        n = len(word1)
        operations = 0
        i = 0
        
        while i < n:
            if word1[i] != word2[i]:
                j = i
                while j < n and word1[j] != word2[j]:
                    j += 1
                if j - i > 1:
                    operations += 2
                else:
                    operations += 1
                i = j
            else:
                i += 1
        
        return operations