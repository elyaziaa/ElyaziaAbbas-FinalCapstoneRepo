class Solution:
    def generateString(self, str1: str, str2: str):
        n = len(str1)
        m = len(str2)
        result = ""
        
        for i in range(n):
            if str1[i] == 'T':
                result += str2
            else:
                result += chr(ord('a') + i)
        
        return result