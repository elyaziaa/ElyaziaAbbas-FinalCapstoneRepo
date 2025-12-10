class Solution:
    def generateKey(self, num1, num2, num3):
        str1 = str(num1).zfill(4)
        str2 = str(num2).zfill(4)
        str3 = str(num3).zfill(4)
        
        key = ""
        for i in range(4):
            key += min(str1[i], str2[i], str3[i])
        
        return int(key)