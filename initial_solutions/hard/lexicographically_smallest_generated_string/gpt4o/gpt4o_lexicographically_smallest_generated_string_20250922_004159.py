class Solution:
    def generateString(self, str1, str2):
        n, m = len(str1), len(str2)
        word = [''] * (n + m - 1)
        
        for i in range(n):
            if str1[i] == 'T':
                if i + m - 1 >= len(word):
                    return ""
                if word[i:i + m] == [''] * m:
                    word[i:i + m] = str2
                elif word[i:i + m] != list(str2):
                    return ""
        
        for i in range(n):
            if str1[i] == 'F':
                if i + m - 1 >= len(word):
                    continue
                if word[i:i + m] == list(str2):
                    return ""
        
        for i in range(len(word)):
            if word[i] == '':
                word[i] = 'a'
        
        return ''.join(word)